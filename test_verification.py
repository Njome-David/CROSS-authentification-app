#!/usr/bin/env python3
"""
Script de test pour debugger la vérification - VERSION CORRIGÉE
"""

import sys,hashlib
import os
sys.path.append('.')

from crypto import CrossCrypto
from models import Database

def test_verification():
    """Teste le processus de signature et vérification"""
    print("🧪 Test de vérification CROSS - VERSION CORRIGÉE...")
    
    crypto = CrossCrypto()
    db = Database()
    
    # Créer un fichier test
    test_file = "test_document.pdf"
    with open(test_file, 'w') as f:
        f.write("Ceci est un document de test pour CROSS")
    
    try:
        # Générer une paire de clés de test
        private_key, public_key = crypto.generate_key_pair("test_user")
        print(f"✅ Clés générées:")
        print(f"   Privée: {private_key['private_seed'][:32]}...")
        print(f"   Publique: {public_key['public_hash'][:32]}...")
        
        # Vérifier la cohérence des clés
        expected_public_hash = hashlib.sha256(private_key['private_seed'].encode()).hexdigest()
        if public_key['public_hash'] != expected_public_hash:
            print(f"❌ Incohérence des clés!")
            print(f"   Public hash attendu: {expected_public_hash[:32]}...")
            print(f"   Public hash obtenu: {public_key['public_hash'][:32]}...")
            return False
        else:
            print("✅ Clés cohérentes")
        
        # Signer le document
        print("\n🔏 Signature du document...")
        signature_data, logs = crypto.sign_document(test_file, private_key, "test_user")
        
        for log in logs:
            print(f"   {log}")
        
        # Vérifier la signature
        print("\n🔍 Vérification de la signature...")
        is_valid, message, verify_logs = crypto.verify_signature(test_file, signature_data, public_key)
        
        for log in verify_logs:
            print(f"   {log}")
        
        print(f"\n🎯 Résultat: {message}")
        print(f"📊 Validité: {'✅ VALIDE' if is_valid else '❌ INVALIDE'}")
        
        return is_valid
        
    except Exception as e:
        print(f"💥 Erreur: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    finally:
        # Nettoyer
        if os.path.exists(test_file):
            os.remove(test_file)

if __name__ == "__main__":
    success = test_verification()
    sys.exit(0 if success else 1)