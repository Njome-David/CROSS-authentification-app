import json
import os
import hashlib
from datetime import datetime
from typing import Dict, List, Optional

class User:
    """Représente un utilisateur/authorité du système"""
    
    ROLES = ['GOUVERNEUR', 'DOCTEUR', 'POLICE', 'ADMINISTRATEUR', 'NOTAIRE']
    
    def __init__(self, user_id: str, username: str, role: str, password_hash: str = None):
        self.user_id = user_id
        self.username = username
        self.role = role
        self.password_hash = password_hash
        self.public_key = None
        self.private_key = None
        self.private_key_encrypted = None
        self.created_at = datetime.now().isoformat()
    
    def set_password(self, password: str):
        """Hash le mot de passe"""
        self.password_hash = hashlib.sha256(password.encode()).hexdigest()
    
    def check_password(self, password: str) -> bool:
        """Vérifie le mot de passe"""
        return self.password_hash == hashlib.sha256(password.encode()).hexdigest()
    
    def to_dict(self) -> Dict:
        """Convertit l'utilisateur en dictionnaire"""
        return {
            'user_id': self.user_id,
            'username': self.username,
            'role': self.role,
            'password_hash': self.password_hash,
            'public_key': self.public_key,
            'private_key': self.private_key,
            'private_key_encrypted': self.private_key_encrypted,
            'created_at': self.created_at
        }
    
    @classmethod
    def from_dict(cls, data: Dict):
        """Crée un utilisateur à partir d'un dictionnaire"""
        user = cls(data['user_id'], data['username'], data['role'])
        user.password_hash = data['password_hash']
        user.public_key = data.get('public_key')
        user.private_key = data.get('private_key')
        user.private_key_encrypted = data.get('private_key_encrypted')
        user.created_at = data.get('created_at', datetime.now().isoformat())
        return user

class Signature:
    """Représente une signature CROSS"""
    
    def __init__(self, signature_id: str, document_hash: str, user_id: str, 
                 signature_data: Dict, document_name: str):
        self.signature_id = signature_id
        self.document_hash = document_hash
        self.user_id = user_id
        self.signature_data = signature_data
        self.document_name = document_name
        self.timestamp = datetime.now().isoformat()
    
    def to_dict(self) -> Dict:
        return {
            'signature_id': self.signature_id,
            'document_hash': self.document_hash,
            'user_id': self.user_id,
            'signature_data': self.signature_data,
            'document_name': self.document_name,
            'timestamp': self.timestamp
        }

class Database:
    """Gestionnaire de base de données JSON"""
    
    def __init__(self, data_dir: str = 'data'):
        self.data_dir = data_dir
        self.users_file = os.path.join(data_dir, 'users.json')
        self.signatures_dir = os.path.join(data_dir, 'signatures')
        self.keys_dir = os.path.join(data_dir, 'keys')
        
        os.makedirs(data_dir, exist_ok=True)
        os.makedirs(self.signatures_dir, exist_ok=True)
        os.makedirs(self.keys_dir, exist_ok=True)
    
    def load_users(self) -> Dict[str, User]:
        """Charge tous les utilisateurs"""
        if not os.path.exists(self.users_file):
            return {}
        
        with open(self.users_file, 'r') as f:
            data = json.load(f)
        
        return {user_id: User.from_dict(user_data) for user_id, user_data in data.items()}
    
    def save_users(self, users: Dict[str, User]):
        """Sauvegarde tous les utilisateurs"""
        data = {user_id: user.to_dict() for user_id, user in users.items()}
        with open(self.users_file, 'w') as f:
            json.dump(data, f, indent=2)
    
    def save_signature(self, signature: Signature):
        """Sauvegarde une signature"""
        sig_file = os.path.join(self.signatures_dir, f"{signature.signature_id}.json")
        with open(sig_file, 'w') as f:
            json.dump(signature.to_dict(), f, indent=2)
    
    def load_signatures(self) -> List[Signature]:
        """Charge toutes les signatures"""
        signatures = []
        for filename in os.listdir(self.signatures_dir):
            if filename.endswith('.json'):
                with open(os.path.join(self.signatures_dir, filename), 'r') as f:
                    data = json.load(f)
                    signature = Signature(
                        data['signature_id'],
                        data['document_hash'],
                        data['user_id'],
                        data['signature_data'],
                        data['document_name']
                    )
                    signature.timestamp = data['timestamp']
                    signatures.append(signature)
        return signatures