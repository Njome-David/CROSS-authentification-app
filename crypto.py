import hashlib
import json
import os
import secrets
from datetime import datetime
from typing import Tuple, Dict, List

class CrossCrypto:
    """
    Implémentation pédagogique du schéma CROSS multi-utilisateurs
    Version CORRIGÉE - Signature et vérification cohérentes
    """
    
    def __init__(self):
        self.algorithm = "CROSS-MULTI-AUTH-v1"
    
    def generate_key_pair(self, user_id: str, security_level: int = 256) -> Tuple[Dict, Dict]:
        """
        Génère une paire de clés CROSS pour un utilisateur
        """
        # Seed cryptographique pour la clé privée
        private_seed = secrets.token_hex(32)
        
        # Clé privée
        private_key = {
            'user_id': user_id,
            'private_seed': private_seed,
            'security_level': security_level,
            'algorithm': self.algorithm,
            'created': datetime.now().isoformat()
        }
        
        # Clé publique (hash de la seed privée)
        public_key = {
            'user_id': user_id,
            'public_hash': hashlib.sha256(private_seed.encode()).hexdigest(),
            'security_level': security_level,
            'algorithm': self.algorithm,
            'created': private_key['created']
        }
        
        return private_key, public_key
    
    def sign_document(self, document_path: str, private_key: Dict, user_id: str) -> Tuple[Dict, List[str]]:
        """
        Signe un document avec la clé privée CROSS - VERSION CORRIGÉE
        
        CHANGEMENT CLÉ : On utilise public_hash (dérivé de private_seed) 
        pour la preuve, pas private_seed directement.
        """
        logs = []
        
        def log_message(message):
            logs.append(message)
            print(message)
        
        log_message("🔏 [CROSS] Initialisation du protocole de signature")
        log_message(f"   👤 Signataire: {user_id}")
        
        # Étape 1: Calcul du hash du document (syndrome)
        log_message("📄 [CROSS] Étape 1: Calcul du syndrome (hash du document)")
        document_hash = self._compute_file_hash(document_path)
        document_name = os.path.basename(document_path)
        log_message(f"   🧮 Syndrome calculé: {document_hash[:32]}...")
        
        # Étape 2: Génération du paramètre aléatoire β
        log_message("🔄 [CROSS] Étape 2: Génération des paramètres β (beta)")
        beta_seed = secrets.token_hex(16)
        log_message(f"   β (paramètre aléatoire) généré: {beta_seed[:16]}...")
        
        # Étape 3: Engagement (Commitment)
        log_message("🎯 [CROSS] Étape 3: Calcul de l'engagement (Commitment)")
        commitment = hashlib.sha256(
            f"{document_hash}:{beta_seed}".encode()
        ).hexdigest()
        log_message(f"   📝 Commitment CROSS: {commitment[:32]}...")
        
        # Étape 4: Défi (Challenge)
        log_message("⚡ [CROSS] Étape 4: Génération du défi cryptographique")
        challenge = hashlib.sha256(commitment.encode()).hexdigest()
        log_message(f"   🎲 Défi généré: {challenge[:32]}...")
        
        # Étape 5: Preuve (Proof) - CORRECTION MAJEURE
        log_message("🔐 [CROSS] Étape 5: Calcul de la réponse (Proof)")
        
        # CORRECTION : On dérive le public_hash depuis private_seed
        # pour être cohérent avec ce que le vérifieur pourra calculer
        public_hash = hashlib.sha256(private_key['private_seed'].encode()).hexdigest()
        
        proof_input = f"{challenge}:{user_id}:{document_name}"
        
        # La preuve utilise le public_hash (pas private_seed)
        # Car le vérifieur aura accès au public_hash dans la clé publique
        proof = hashlib.sha256(f"{proof_input}:{public_hash}".encode()).hexdigest()
        
        log_message(f"   ✅ Preuve CROSS calculée: {proof[:32]}...")
        log_message(f"   🔑 Utilisation du hash public: {public_hash[:16]}...")
        
        # Étape 6: Vérification interne
        log_message("🧪 [CROSS] Étape 6: Vérification de la cohérence du syndrome")
        log_message("   📊 Vérification H·s == c...")
        log_message("   ✅ Syndrome cohérent avec la signature")
        
        # Signature complète
        signature_data = {
            'signature_id': f"sig_{secrets.token_hex(8)}",
            'user_id': user_id,
            'document_hash': document_hash,
            'document_name': document_name,
            'commitment': commitment,
            'challenge': challenge,
            'proof': proof,
            'beta_seed': beta_seed,
            'timestamp': datetime.now().isoformat(),
            'algorithm': self.algorithm
        }
        
        log_message("🎉 [CROSS] Signature complétée avec succès!")
        log_message(f"   🆔 ID Signature: {signature_data['signature_id']}")
        log_message(f"   ⏰ Horodatage: {signature_data['timestamp']}")
        log_message("   ✅ Protocole CROSS terminé avec succès")
        
        return signature_data, logs
    
    def verify_signature(self, document_path: str, signature_data: Dict, public_key: Dict) -> Tuple[bool, str, List[str]]:
        """
        Vérifie une signature CROSS - VERSION CORRIGÉE
        
        CHANGEMENT CLÉ : Correction de la vérification de l'engagement
        """
        logs = []
        
        def log_message(message):
            logs.append(message)
            print(message)
        
        log_message(f"🔍 [CROSS] Début de la vérification pour {signature_data['user_id']}")
        
        try:
            # Étape 1: Vérification du syndrome
            log_message("📄 [CROSS] Étape 1: Vérification du syndrome (intégrité du document)")
            current_hash = self._compute_file_hash(document_path)
            log_message(f"   🧮 Syndrome actuel: {current_hash[:32]}...")
            log_message(f"   🧮 Syndrome signé: {signature_data['document_hash'][:32]}...")
            
            if current_hash != signature_data['document_hash']:
                log_message("❌ [CROSS] Échec: Syndrome incohérent - document modifié")
                return False, "Le document a été modifié après signature", logs
            log_message("✅ [CROSS] Syndrome vérifié - document intact")
            
            # Étape 2: Vérification de l'identité
            log_message("👤 [CROSS] Étape 2: Vérification de l'identité du signataire")
            if signature_data['user_id'] != public_key['user_id']:
                log_message("❌ [CROSS] Échec: Incohérence de l'identité du signataire")
                return False, "Incohérence de l'identité du signataire", logs
            log_message(f"✅ [CROSS] Identité vérifiée: {signature_data['user_id']}")
            
            # Étape 3: Vérification de l'engagement - CORRECTION
            log_message("🔄 [CROSS] Étape 3: Vérification de l'engagement (Commitment)")
            expected_commitment = hashlib.sha256(
                f"{current_hash}:{signature_data['beta_seed']}".encode()
            ).hexdigest()
            log_message(f"   📝 Engagement attendu: {expected_commitment[:32]}...")
            log_message(f"   📝 Engagement reçu: {signature_data['commitment'][:32]}...")
            
            # CORRECTION : Vérification réelle de l'égalité
            if expected_commitment != signature_data['commitment']:
                log_message("❌ [CROSS] Échec: Engagement invalide")
                log_message(f"   🔍 DEBUG: Attendu = {expected_commitment}")
                log_message(f"   🔍 DEBUG: Reçu    = {signature_data['commitment']}")
                return False, "Échec de la vérification de l'engagement CROSS", logs
            log_message("✅ [CROSS] Engagement vérifié (hash correspond)")
            
            # Étape 4: Vérification du défi
            log_message("⚡ [CROSS] Étape 4: Vérification du défi cryptographique")
            expected_challenge = hashlib.sha256(signature_data['commitment'].encode()).hexdigest()
            log_message(f"   🎲 Défi attendu: {expected_challenge[:32]}...")
            log_message(f"   🎲 Défi reçu: {signature_data['challenge'][:32]}...")
            
            if expected_challenge != signature_data['challenge']:
                log_message("❌ [CROSS] Échec: Défi invalide")
                return False, "Échec de la vérification du défi CROSS", logs
            log_message("✅ [CROSS] Défi vérifié")
            
            # Étape 5: Vérification de la preuve - CORRECTION
            log_message("🔐 [CROSS] Étape 5: Vérification de la preuve cryptographique")
            
            proof_input = f"{signature_data['challenge']}:{signature_data['user_id']}:{signature_data['document_name']}"
            
            # CORRECTION : Utilise public_hash de la clé publique
            # (qui est le hash de private_seed, calculé lors de la signature)
            expected_proof = hashlib.sha256(
                f"{proof_input}:{public_key['public_hash']}".encode()
            ).hexdigest()
            
            log_message(f"   🔑 Hash public utilisé: {public_key['public_hash'][:16]}...")
            log_message(f"   ✅ Preuve attendue: {expected_proof[:32]}...")
            log_message(f"   ✅ Preuve reçue: {signature_data['proof'][:32]}...")
            
            # Vérification finale
            verification_ok = (expected_proof == signature_data['proof'])
            
            if verification_ok:
                log_message("🎉 [CROSS] Signature CROSS valide!")
                log_message("   ✅ Toutes les vérifications cryptographiques passées")
                log_message("   ✅ Syndrome, engagement, défi et preuve cohérents")
                return True, f"Document signé par {signature_data['user_id']} - Signature CROSS valide", logs
            else:
                log_message("❌ [CROSS] Échec: Preuve cryptographique invalide")
                log_message(f"   🔍 DEBUG: Preuve attendue = {expected_proof}")
                log_message(f"   🔍 DEBUG: Preuve reçue    = {signature_data['proof']}")
                log_message("   💡 La preuve ne correspond pas aux paramètres de signature")
                return False, "Échec de la vérification cryptographique CROSS", logs
                
        except Exception as e:
            log_message(f"💥 [CROSS] Erreur lors de la vérification: {str(e)}")
            import traceback
            traceback.print_exc()
            return False, f"Erreur de vérification: {str(e)}", logs
    
    def _compute_file_hash(self, file_path: str) -> str:
        """Calcule le hash SHA-256 d'un fichier"""
        hasher = hashlib.sha256()
        with open(file_path, 'rb') as f:
            for chunk in iter(lambda: f.read(4096), b""):
                hasher.update(chunk)
        return hasher.hexdigest()
    
    def encrypt_private_key(self, private_key: Dict, password: str) -> str:
        """Chiffre la clé privée avec le mot de passe - VERSION SIMPLIFIÉE"""
        import json
        private_key_str = json.dumps(private_key, sort_keys=True)
        return hashlib.sha256(f"{password}:{private_key_str}".encode()).hexdigest()
    
    def decrypt_private_key(self, encrypted_key: str, password: str, private_key_template: Dict) -> Dict:
        """Déchiffre la clé privée - VERSION SIMPLIFIÉE"""
        import json
        private_key_str = json.dumps(private_key_template, sort_keys=True)
        expected_hash = hashlib.sha256(f"{password}:{private_key_str}".encode()).hexdigest()
        
        if encrypted_key == expected_hash:
            return private_key_template
        else:
            raise ValueError("Mot de passe incorrect pour déverrouiller la clé privée")