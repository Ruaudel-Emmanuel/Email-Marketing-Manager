#!/bin/bash
# Script d'installation pour Email Marketing Manager

echo "======================================"
echo "📧 Email Marketing Manager Setup"
echo "======================================"
echo ""

# Vérifier Python
echo "✓ Vérification de Python..."
python3 --version
if [ $? -ne 0 ]; then
    echo "❌ Python 3 n'est pas installé!"
    exit 1
fi

# Créer environnement virtuel
echo ""
echo "✓ Création de l'environnement virtuel..."
python3 -m venv venv
source venv/bin/activate

# Installer les dépendances
echo ""
echo "✓ Installation des dépendances..."
pip install --upgrade pip
pip install -r requirements.txt

echo ""
echo "======================================"
echo "✅ Installation terminée!"
echo "======================================"
echo ""
echo "Pour démarrer le serveur:"
echo "  1. Activez l'environnement: source venv/bin/activate"
echo "  2. Lancez le serveur: python main.py"
echo "  3. Ouvrez: http://localhost:8000"
echo ""
