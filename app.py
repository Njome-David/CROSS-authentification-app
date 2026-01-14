from flask import Flask, render_template, request, redirect, url_for, flash, jsonify, send_file
from flask import session 
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
import os
import secrets
from werkzeug.utils import secure_filename

from models import Database, User, Signature
from crypto import CrossCrypto
from auth import AuthManager, LoginUser
from user_manager import UserManager  # NOUVEAU IMPORT

# Configuration
app = Flask(__name__)
app.secret_key = 'cross-multi-auth-secret-key-2024'

# Initialisation
db = Database()
crypto = CrossCrypto()
auth_manager = AuthManager(db)
user_manager = UserManager(db, crypto)  # NOUVEAU

# Configuration Flask-Login
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

@login_manager.user_loader
def load_user(user_id):
    users = db.load_users()
    user_data = users.get(user_id)
    if user_data:
        return LoginUser(user_data)
    return None

# Configuration upload
UPLOAD_FOLDER = 'documents'
ALLOWED_EXTENSIONS = {'pdf'}
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def init_default_users():
    """Initialise les utilisateurs par défaut si nécessaire - COMPLÈTEMENT CORRIGÉ"""
    users = db.load_users()
    if not users:
        print("🔄 Création des utilisateurs par défaut...")
        
        default_users = [
            ('Gouverneur', 'GOUVERNEUR', 'gov123'),
            ('Docteur Principal', 'DOCTEUR', 'doc123'),
            ('Chef de Police', 'POLICE', 'pol123'),
            ('Administrateur', 'ADMINISTRATEUR', 'admin123')
        ]
        
        for username, role, password in default_users:
            try:
                user_id = generate_user_id(role, users)
                user = User(user_id, username, role)
                user.set_password(password)
                
                # Génération des clés CROSS
                private_key, public_key = crypto.generate_key_pair(user_id)
                user.private_key = private_key
                user.public_key = public_key
                
                # Sauvegarde immédiate
                users[user_id] = user
                db.save_users(users)
                
                print(f"✅ {role} créé: {username} ({user_id})")
                
            except Exception as e:
                print(f"❌ Erreur création {username}: {str(e)}")
        
        print("🎉 Tous les utilisateurs par défaut créés avec succès!")

def generate_user_id(role: str, existing_users: dict) -> str:
    """Génère un ID utilisateur unique basé sur le rôle"""
    prefix_map = {
        'GOUVERNEUR': 'gov',
        'DOCTEUR': 'doc', 
        'POLICE': 'pol',
        'ADMINISTRATEUR': 'admin'
    }
    prefix = prefix_map.get(role, 'user')
    
    # Trouver le prochain numéro disponible
    existing_numbers = []
    for user_id in existing_users.keys():
        if user_id.startswith(prefix):
            try:
                num = int(user_id[len(prefix):])
                existing_numbers.append(num)
            except ValueError:
                continue
    
    next_num = max(existing_numbers) + 1 if existing_numbers else 1
    return f"{prefix}{next_num:03d}"


# Routes
@app.route('/')
def index():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        user = auth_manager.authenticate_user(username, password)
        
        if user:
            login_user(LoginUser(user))
            flash(f'Bienvenue {user.role} {user.username}!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Identifiants incorrects', 'error')
    
    return render_template('login.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Déconnexion réussie', 'info')
    return redirect(url_for('login'))

@app.route('/dashboard')
@login_required
def dashboard():
    users = db.load_users()
    signatures = db.load_signatures()
    user_signatures = [s for s in signatures if s.user_id == current_user.user.user_id]
    
    return render_template('dashboard.html', 
                         user=current_user.user,
                         signatures=user_signatures,
                         total_users=len(users))


@app.route('/sign', methods=['GET', 'POST'])
@login_required
def sign_document():
    if request.method == 'POST':
        if 'document' not in request.files:
            flash('Aucun fichier sélectionné', 'error')
            return redirect(request.url)
        
        file = request.files['document']
        if file.filename == '':
            flash('Aucun fichier sélectionné', 'error')
            return redirect(request.url)
        
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(file_path)
            
            try:
                # Récupération de la clé privée
                password = request.form['password']
                user = current_user.user
                
                # Vérification du mot de passe
                if not user.check_password(password):
                    flash('Mot de passe incorrect', 'error')
                    return redirect(request.url)
                
                # Utiliser la clé privée stockée directement
                if not user.private_key:
                    # Régénérer si nécessaire
                    private_key, _ = crypto.generate_key_pair(user.user_id)
                    user.private_key = private_key
                    # Mettre à jour la base
                    users = db.load_users()
                    users[user.user_id] = user
                    db.save_users(users)
                
                # Signature du document avec logs
                signature_data, logs = crypto.sign_document(file_path, user.private_key, user.user_id)
                
                # Sauvegarde de la signature
                signature = Signature(
                    signature_data['signature_id'],
                    signature_data['document_hash'],
                    user.user_id,
                    signature_data,
                    filename
                )
                db.save_signature(signature)
                
                # Afficher directement sur la même page au lieu d'utiliser session
                return render_template('sign.html', 
                                    user=current_user.user,
                                    logs=logs,
                                    signature_id=signature.signature_id,
                                    document_name=filename,
                                    show_results=True)
                
            except Exception as e:
                flash(f'❌ Erreur lors de la signature: {str(e)}', 'error')
        
        else:
            flash('Format de fichier non autorisé. Seuls les PDF sont acceptés.', 'error')
    
    return render_template('sign.html', user=current_user.user, show_results=False)


@app.route('/verify', methods=['GET', 'POST'])
def verify_document():
    users = db.load_users()
    signatures = db.load_signatures()
    
    if request.method == 'POST':
        if 'document' not in request.files:
            flash('Aucun fichier sélectionné', 'error')
            return redirect(request.url)
        
        file = request.files['document']
        if file.filename == '':
            flash('Aucun fichier sélectionné', 'error')
            return redirect(request.url)
        
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(file_path)
            
            # Recherche de signatures correspondantes
            document_hash = crypto._compute_file_hash(file_path)
            matching_signatures = []
            all_logs = []
            
            for signature in signatures:
                if signature.document_hash == document_hash:
                    signer = users.get(signature.user_id)
                    if signer:
                        # Vérification cryptographique avec logs
                        is_valid, message, verification_logs = crypto.verify_signature(
                            file_path, signature.signature_data, signer.public_key
                        )
                        all_logs.extend(verification_logs)
                        matching_signatures.append({
                            'signature': signature,
                            'signer': signer,
                            'is_valid': is_valid,
                            'message': message
                        })
            
            return render_template('verify.html', 
                                 matches=matching_signatures,
                                 document_name=filename,
                                 logs=all_logs,
                                 show_results=True)
    
    return render_template('verify.html', matches=None, logs=[], show_results=False)

@app.route('/admin')
@login_required
def admin():
    if current_user.user.role != 'ADMINISTRATEUR':
        flash('Accès réservé aux administrateurs', 'error')
        return redirect(url_for('dashboard'))
    
    users = db.load_users()
    signatures = db.load_signatures()
    
    return render_template('admin.html', 
                         users=users.values(), 
                         signatures=signatures,
                         current_user=current_user.user)

@app.route('/add-user', methods=['GET', 'POST'])
def add_user():
    """Ajouter un nouvel utilisateur - ACCESSIBLE SANS LOGIN"""
    if request.method == 'POST':
        username = request.form['username']
        role = request.form['role']
        password = request.form['password']
        confirm_password = request.form['confirm_password']
        
        # Validation
        if password != confirm_password:
            flash('Les mots de passe ne correspondent pas', 'error')
            return redirect(request.url)
        
        if len(password) < 4:
            flash('Le mot de passe doit contenir au moins 4 caractères', 'error')
            return redirect(request.url)
        
        try:
            result = user_manager.create_user(username, role, password)
            flash(f'✅ Utilisateur {username} créé avec succès! ID: {result["user_id"]}', 'success')
            return redirect(url_for('login'))  # Rediriger vers login après création
        except Exception as e:
            flash(f'❌ Erreur lors de la création: {str(e)}', 'error')
    
    return render_template('add_user.html')

@app.route('/my-keys', methods=['GET', 'POST'])
@login_required
def my_keys():
    """Afficher les clés de l'utilisateur"""
    private_key_info = None
    public_key_info = None
    
    if request.method == 'POST':
        password = request.form['password']
        try:
            private_key_info = user_manager.get_user_private_key_info(current_user.user, password)
            public_key_info = current_user.user.public_key
        except ValueError as e:
            flash(f'❌ {str(e)}', 'error')
    
    return render_template('my_keys.html', 
                         private_key_info=private_key_info,
                         public_key_info=public_key_info)

@app.route('/public-keys')
def public_keys():
    """API pour récupérer toutes les clés publiques"""
    try:
        all_public_keys = user_manager.get_all_public_keys()
        return jsonify(all_public_keys)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/users')
@login_required
def api_users():
    """API pour récupérer les utilisateurs (public keys)"""
    users = db.load_users()
    public_info = []
    for user in users.values():
        public_info.append({
            'user_id': user.user_id,
            'username': user.username,
            'role': user.role,
            'public_key': user.public_key,
            'created_at': user.created_at
        })
    return jsonify(public_info)

if __name__ == '__main__':
    init_default_users()
    app.run(debug=True, host='0.0.0.0', port=5000)