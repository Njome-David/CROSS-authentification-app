🏛️ Manuel d'Utilisation - Système CROSS Multi-Authorités
📋 Table des Matières

    Introduction

    Installation

    Utilisateurs par Défaut

    Guide d'Utilisation

    Fonctionnalités Avancées

    Dépannage

🎯 Introduction

Le Système CROSS Multi-Authorités est une application web pédagogique qui simule un environnement de signature cryptographique multi-utilisateurs basé sur le schéma CROSS (Code-Based Signature Scheme).
Objectifs Pédagogiques

    Comprendre le fonctionnement des signatures cryptographiques multi-autorités

    Illustrer le schéma CROSS de manière simplifiée

    Démontrer l'authentification et la vérification de documents

    Simuler un environnement professionnel de signature électronique

⚙️ Installation
Prérequis

    Python 3.8 ou supérieur

    Pip (gestionnaire de paquets Python)

    Navigateur web moderne

Installation pas à pas

    Téléchargement et extraction
    bash

# Créer un répertoire pour l'application
mkdir cross-multi-auth
cd cross-multi-auth

Création de l'environnement virtuel (recommandé)
bash

python -m venv cross_env
source cross_env/bin/activate  # Linux/Mac
# OU
cross_env\Scripts\activate    # Windows

Installation des dépendances
bash

pip install Flask==3.0.0 Flask-Login==0.6.3 Werkzeug==3.0.1 PyPDF2==3.0.1

Structure des fichiers
text

cross-multi-auth/
├── app.py
├── models.py
├── auth.py
├── crypto.py
├── templates/
│   ├── base.html
│   ├── login.html
│   ├── dashboard.html
│   ├── sign.html
│   ├── verify.html
│   └── admin.html
├── static/
│   ├── style.css
│   └── script.js
└── data/ (créé automatiquement)

Lancement de l'application
bash

python app.py

    Accès à l'application

        Ouvrir un navigateur web

        Aller à l'adresse : http://localhost:5000

👥 Utilisateurs par Défaut

L'application crée automatiquement 4 utilisateurs de démonstration :
Rôle	Identifiant	Mot de passe	Description
👑 Gouverneur	Gouverneur	gov123	Autorité gouvernementale suprême
⚕️ Docteur Principal	Docteur Principal	doc123	Autorité médicale
👮 Chef de Police	Chef de Police	pol123	Autorité policière
⚙️ Administrateur	Administrateur	admin123	Accès complet au système
🚀 Guide d'Utilisation
1. Connexion au Système

    Accéder à la page de connexion

        Ouvrir http://localhost:5000

        Saisir identifiant et mot de passe

        Cliquer sur "Se connecter"

    Tableau de bord personnel

        Vue d'ensemble de votre profil

        Accès rapide aux fonctionnalités

        Historique de vos signatures

2. Signature d'un Document

    Depuis le tableau de bord

        Cliquer sur "📝 Signer un Document"

        Ou utiliser le menu de navigation

    Sélection du document

        Cliquer sur "Parcourir"

        Sélectionner un fichier PDF

        Taille maximale : 10MB

    Confirmation de sécurité

        Saisir votre mot de passe

        Cliquer sur "🖊️ Signer le Document"

    Processus de signature

        Calcul du hash cryptographique

        Génération de la signature CROSS

        Horodatage et enregistrement

        Affichage du ID de signature

3. Vérification d'une Signature

    Accès à la vérification

        Cliquer sur "🔍 Vérifier une Signature"

        Sélectionner un document PDF

    Résultats de vérification

        ✅ Signature valide : Document authentique

        ❌ Signature invalide : Document modifié ou non signé

        👤 Identification du signataire

    Informations affichées

        Identité du signataire

        Date et heure de signature

        Statut de validité

        Hash cryptographique

4. Administration (Accès restreint)

Accès réservé à l'Administrateur

    Panel d'administration

        Vue globale des utilisateurs

        Statistiques du système

        Registre complet des signatures

    Supervision

        Monitoring de l'activité

        Gestion des autorités

        Audit des signatures

🔧 Fonctionnalités Avancées
Architecture Multi-Autorités

    Rôles distincts : Chaque autorité a sa propre identité cryptographique

    Clés individuelles : Paire de clés unique par utilisateur

    Séparation des pouvoirs : Chaque rôle a des permissions spécifiques

Processus Cryptographique CROSS

    KeyGen : Génération de paires de clés par autorité

    Sign : Signature avec engagement et preuve CROSS

    Verify : Vérification cryptographique de l'authenticité

Sécurité et Intégrité

    Hash cryptographique : SHA-256 pour l'intégrité des documents

    Authentification : Système de login sécurisé

    Horodatage : Traçabilité temporelle des signatures

    Non-répudiation : Impossibilité de nier une signature

🛠️ Dépannage
Problèmes Courants

    Erreur de connexion
    text

Solution : Vérifier identifiant/mot de passe - Utiliser les comptes de démonstration

Document non accepté
text

Solution : S'assurer que le fichier est en PDF et < 10MB

Erreur de signature
text

Solution : Vérifier le mot de passe - Redémarrer l'application

Port déjà utilisé
text

Solution : Changer le port dans app.py - ligne : app.run(port=5001)

Journalisation et Debug

    Les logs s'affichent dans la console

    Erreurs détaillées en mode debug

    Fichiers de données dans data/

🔒 Aspects Sécuritaires Pédagogiques
Ce qui est simulé

    Schéma CROSS simplifié

    Chiffrement basique des clés privées

    Authentification par mot de passe hashé

Limitations (version pédagogique)

    Non adapté à la production

    Chiffrement simplifié

    Stockage local des données

📞 Support

Pour toute question ou problème :

    Consulter ce manuel

    Vérifier les logs de la console

    Tester avec les comptes de démonstration

🚀 Bonne utilisation du Système CROSS Multi-Authorités !

*Version 1.0 - Janvier 2024 - Application Pédagogique*
text


## 🚀 Instructions Finales de Lancement

```bash
# 1. Créer la structure
mkdir -p cross-multi-auth/{templates,static,data,documents}
cd cross-multi-auth

# 2. Placer tous les fichiers dans les bons dossiers
# - Les .py à la racine
# - Les .html dans templates/
# - style.css et script.js dans static/

# 3. Installation et lancement
python -m venv cross_env
source cross_env/bin/activate
pip install Flask==3.0.0 Flask-Login==0.6.3 Werkzeug==3.0.1 PyPDF2==3.0.1

# 4. Lancer l'application
python app.py

# 5. Accéder à http://localhost:5000

L'application est maintenant complètement opérationnelle avec interface web professionnelle, gestion multi-utilisateurs, et manuel d'utilisation complet !