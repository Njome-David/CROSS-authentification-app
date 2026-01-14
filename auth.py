from flask_login import UserMixin, LoginManager
from models import User, Database

class AuthManager:
    """Gestionnaire d'authentification corrigé"""
    
    def __init__(self, db: Database):
        self.db = db
        self.login_manager = LoginManager()
        self.login_manager.login_view = 'login'
    
    def init_app(self, app):
        """Initialise Flask-Login"""
        self.login_manager.init_app(app)
        
        @self.login_manager.user_loader
        def load_user(user_id):
            users = self.db.load_users()
            user_data = users.get(user_id)
            if user_data:
                return LoginUser(user_data)
            return None
    
    def authenticate_user(self, username: str, password: str):
        """Authentifie un utilisateur - CORRIGÉ"""
        users = self.db.load_users()
        for user_id, user in users.items():
            if user.username == username and user.check_password(password):
                return user
        return None

# Pour Flask-Login compatibility
class LoginUser(UserMixin):
    def __init__(self, user: User):
        self.user = user
        self.id = user.user_id  # Correction importante !
    
    def get_id(self):
        return self.user.user_id