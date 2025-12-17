#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Script de test pour vérifier que l'installation et l'API fonctionnent correctement
"""

import subprocess
import time
import requests
import sys
from pathlib import Path

def print_header(text):
    """Affiche un en-tête"""
    print("\n" + "="*60)
    print(f"  {text}")
    print("="*60 + "\n")

def check_python():
    """Vérifie que Python 3.8+ est installé"""
    print("✓ Vérification de Python...")
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print(f"  ❌ Python 3.8+ requis (vous avez {version.major}.{version.minor})")
        return False
    print(f"  ✅ Python {version.major}.{version.minor} trouvé")
    return True

def check_dependencies():
    """Vérifie que les dépendances sont installées"""
    print("\n✓ Vérification des dépendances...")
    
    required = ['fastapi', 'uvicorn', 'pydantic', 'email_validator', 'pandas']
    missing = []
    
    for package in required:
        try:
            __import__(package)
            print(f"  ✅ {package}")
        except ImportError:
            print(f"  ❌ {package} (manquant)")
            missing.append(package)
    
    if missing:
        print(f"\n  Pour installer les dépendances manquantes:")
        print(f"  pip install -r requirements.txt")
        return False
    
    return True

def check_files():
    """Vérifie que les fichiers essentiels existent"""
    print("\n✓ Vérification des fichiers...")
    
    required_files = {
        'main.py': 'API FastAPI',
        'index_v2.html': 'Interface web',
        'requirements.txt': 'Dépendances',
    }
    
    all_exist = True
    for filename, description in required_files.items():
        exists = Path(filename).exists()
        status = "✅" if exists else "❌"
        print(f"  {status} {filename} ({description})")
        if not exists:
            all_exist = False
    
    return all_exist

def test_api():
    """Teste les endpoints de l'API"""
    print("\n✓ Test des endpoints API...")
    
    base_url = "http://localhost:8000"
    
    tests = [
        ("GET", "/", "Route de base"),
        ("GET", "/docs", "Documentation Swagger"),
        ("GET", "/smtp-presets", "Récupération des presets"),
    ]
    
    all_ok = True
    for method, path, description in tests:
        try:
            if method == "GET":
                response = requests.get(f"{base_url}{path}", timeout=5)
            
            if response.status_code < 400:
                print(f"  ✅ {method} {path} - {description}")
            else:
                print(f"  ❌ {method} {path} - Code {response.status_code}")
                all_ok = False
        except requests.exceptions.ConnectionError:
            print(f"  ⚠️  {method} {path} - Impossible de se connecter")
            print(f"      (Le serveur doit être démarré: python main.py)")
            all_ok = False
        except Exception as e:
            print(f"  ❌ {method} {path} - {str(e)}")
            all_ok = False
    
    return all_ok

def test_smtp_connection():
    """Teste la connexion SMTP (simulation)"""
    print("\n✓ Test de configuration SMTP...")
    
    # Ceci est une simulation - en réalité, vous devez fournir des credentials
    print("  ℹ️  Les tests SMTP nécessitent des identifiants valides")
    print("  ℹ️  Utilisez l'interface pour tester votre configuration")
    
    return True

def main():
    """Fonction principale"""
    
    print_header("📧 Email Marketing Manager - Test d'installation")
    
    # Vérifications préalables
    checks = [
        ("Python", check_python),
        ("Dépendances", check_dependencies),
        ("Fichiers", check_files),
    ]
    
    print("\n📋 VÉRIFICATIONS PRÉALABLES\n")
    
    all_passed = True
    for name, check_func in checks:
        if not check_func():
            all_passed = False
    
    # Tests API (optionnel si le serveur n'est pas lancé)
    print("\n\n📡 TESTS API\n")
    print("ℹ️  Les tests API nécessitent que le serveur soit lancé")
    print("   Lancez dans un autre terminal: python main.py\n")
    
    if test_api():
        print("\n✅ Tous les tests API ont réussi!")
    else:
        print("\n⚠️  Certains tests API ont échoué")
        print("   Assurez-vous que le serveur est lancé: python main.py")
    
    # Résumé final
    print_header("📊 RÉSUMÉ")
    
    if all_passed:
        print("✅ L'installation semble correcte!\n")
        print("📋 Prochaines étapes:")
        print("   1. Lancez le serveur: python main.py")
        print("   2. Ouvrez: http://localhost:8000")
        print("   3. Consultez la documentation: http://localhost:8000/docs")
    else:
        print("❌ Des problèmes ont été détectés.")
        print("   Veuillez corriger les erreurs avant de continuer.")
        print("\n💡 Aide:")
        print("   - Consultez QUICK_START.md pour l'installation")
        print("   - Consultez README_FR.md pour plus de détails")
    
    print("\n")

if __name__ == "__main__":
    main()
