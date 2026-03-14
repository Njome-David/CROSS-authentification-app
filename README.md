# 🏛️ README - Système CROSS Multi-Authorités

## 📋 Table des Matières

    Introduction

    Installation

    Utilisateurs par Défaut

    Guide d'Utilisation

## 🎯 Introduction

Le Système CROSS Multi-Authorités est une application web pédagogique qui simule un environnement de signature cryptographique multi-utilisateurs basé sur le schéma CROSS (Code-Based Signature Scheme).
### Objectifs Pédagogiques

    Comprendre le fonctionnement des signatures cryptographiques multi-autorités

    Illustrer le schéma CROSS de manière simplifiée

    Démontrer l'authentification et la vérification de documents

    Simuler un environnement professionnel de signature électronique

## ⚙️ Installation
Prérequis

    Python 3.8 ou supérieur

    Pip (gestionnaire de paquets Python)

    Navigateur web moderne

## Installation pas à pas

Créer un répertoire pour l'application
```bash
mkdir cross-multi-auth
cd cross-multi-auth
```
Création de l'environnement virtuel (recommandé)
```bash
python -m venv cross_env
source cross_env/bin/activate  # Linux/Mac

# OU
cross_env\Scripts\activate    # Windows
```
Installation des dépendances
```bash
pip install Flask==3.0.0 Flask-Login==0.6.3 Werkzeug==3.0.1 PyPDF2==3.0.1
```
Structure des fichiers
```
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
```
Lancement de l'application
```bash
python app.py

    Accès à l'application

        Ouvrir un navigateur web

        Aller à l'adresse : http://localhost:5000
```
## 👥 Utilisateurs par Défaut
```
L'application crée automatiquement 4 utilisateurs de démonstration :
Rôle	                Identifiant	        Mot de passe	Description
👑 Gouverneur	        Gouverneur	        gov123	      Autorité gouvernementale suprême
⚕️ Docteur Principal	Docteur Principal	  doc123	      Autorité médicale
👮 Chef de Police	    Chef de Police	    pol123	      Autorité policière
⚙️ Administrateur   	Administrateur	    admin123	    Accès complet au système
```
## 🚀 Guide d'Utilisation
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
