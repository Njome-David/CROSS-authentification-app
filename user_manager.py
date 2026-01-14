import json,hashlib
import secrets
from models import Database, User
from crypto import CrossCrypto

class UserManager:
    """Gestionnaire des utilisateurs avec création et gestion des clés"""
    
    def __init__(self, db: Database, crypto: CrossCrypto):
        self.db = db
        self.crypto = crypto
    
    def create_user(self, username: str, role: str, password: str) -> dict:
        """Crée un nouvel utilisateur avec génération de clés - CORRIGÉ"""
        # Validation du rôle
        valid_roles = ['GOUVERNEUR', 'POLICE', 'DOCTEUR']
        if role not in valid_roles:
            raise ValueError(f"Rôle invalide. Doit être parmi: {', '.join(valid_roles)}")
        
        # Génération d'un ID unique
        user_id = self._generate_user_id(role)
        
        # Création de l'utilisateur - CORRECTION : Appel correct du constructeur
        user = User(user_id, username, role)
        user.set_password(password)  # Maintenant ça devrait fonctionner
        
        # Génération des clés CROSS
        private_key, public_key = self.crypto.generate_key_pair(user_id)
        
        # Vérifier que la clé publique est bien dérivée de la privée
        expected_public_hash = hashlib.sha256(private_key['private_seed'].encode()).hexdigest()
        if public_key['public_hash'] != expected_public_hash:
            # Régénérer pour assurer la cohérence
            public_key['public_hash'] = expected_public_hash
        
        # Stockage des clés
        user.private_key = private_key
        user.public_key = public_key
        
        # Sauvegarde
        users = self.db.load_users()
        users[user_id] = user
        self.db.save_users(users)
        
        return {
            'user_id': user_id,
            'username': username,
            'role': role,
            'public_key': public_key,
            'status': 'created'
        }
    
    def _generate_user_id(self, role: str) -> str:
        """Génère un ID utilisateur unique basé sur le rôle"""
        users = self.db.load_users()
        
        # Préfixe basé sur le rôle
        prefix_map = {
            'GOUVERNEUR': 'gov',
            'POLICE': 'pol', 
            'DOCTEUR': 'doc'
        }
        prefix = prefix_map.get(role, 'user')
        
        # Trouver le prochain numéro disponible
        existing_numbers = []
        for user_id in users.keys():
            if user_id.startswith(prefix):
                try:
                    num = int(user_id[len(prefix):])
                    existing_numbers.append(num)
                except ValueError:
                    continue
        
        next_num = max(existing_numbers) + 1 if existing_numbers else 1
        return f"{prefix}{next_num:03d}"
    
    def get_all_public_keys(self) -> list:
        """Récupère toutes les clés publiques du système"""
        users = self.db.load_users()
        public_keys = []
        
        for user in users.values():
            if user.public_key:
                public_keys.append({
                    'user_id': user.user_id,
                    'username': user.username,
                    'role': user.role,
                    'public_key': user.public_key,
                    'created_at': user.created_at
                })
        
        # Trier par rôle pour un affichage cohérent
        public_keys.sort(key=lambda x: x['role'])
        return public_keys
    
    def get_user_private_key_info(self, user: User, password: str) -> dict:
        """Récupère les informations de clé privée - VERSION CORRIGÉE"""
        # CORRECTION : Vérifier d'abord le mot de passe de l'utilisateur
        if not user.check_password(password):
            raise ValueError("Mot de passe incorrect")
        
        # Retourner directement la clé privée stockée
        if hasattr(user, 'private_key') and user.private_key:
            return user.private_key
        else:
            # Régénérer la clé si elle n'existe pas
            private_key, _ = self.crypto.generate_key_pair(user.user_id)
            user.private_key = private_key
            # Mettre à jour la base
            users = self.db.load_users()
            users[user.user_id] = user
            self.db.save_users(users)
            return private_key