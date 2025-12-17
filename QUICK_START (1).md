# 🚀 Quick Start Guide - Email Marketing Manager

## Installation ultra rapide (< 5 minutes)

### Option 1 : Installation automatique (Linux/macOS)

```bash
# Rendez le script exécutable
chmod +x install.sh

# Lancez l'installation
./install.sh

# Activez l'environnement
source venv/bin/activate

# Lancez le serveur
python main.py
```

### Option 2 : Installation manuelle

```bash
# 1. Créer l'environnement virtuel
python3 -m venv venv
source venv/bin/activate  # ou: venv\Scripts\activate (Windows)

# 2. Installer les dépendances
pip install -r requirements.txt

# 3. Lancer le serveur
python main.py
```

### Option 3 : Windows (PowerShell)

```powershell
# 1. Créer l'environnement virtuel
python -m venv venv
.\venv\Scripts\Activate.ps1

# 2. Installer les dépendances
pip install -r requirements.txt

# 3. Lancer le serveur
python main.py
```

---

## 🎯 Premiers pas (< 2 minutes)

### 1. Accéder à l'interface
```
http://localhost:8000
```

### 2. Configurer SMTP (exemple Gmail)
- Cliquez sur "📨 Gmail"
- Email: votre.email@gmail.com
- Mot de passe: [App Password de Gmail](https://myaccount.google.com/apppasswords)
- Cliquez sur "🔍 Tester la config"

### 3. Ajouter des destinataires
Soit:
- Saisie manuelle: "➕ Ajouter un destinataire"
- Import Excel: "📁 Sélectionner un fichier"

### 4. Rédiger l'email
- Objet: "Ma campagne"
- Message: "Bonjour {{prénom}}, ..."
- Cliquez sur "👁️ Prévisualiser"

### 5. Envoyer
- Cliquez sur "✅ Valider la configuration"
- Cliquez sur "🚀 Envoyer les emails"

---

## 📊 Format d'import Excel

Créez un fichier Excel avec ces colonnes:

| email                  | nom       | prénom  |
|------------------------|-----------|---------|
| john@example.com      | Dupont    | Jean    |
| marie@example.com     | Martin    | Marie   |

**Important**: Les colonnes doivent s'appeler exactement: `email`, `nom`, `prénom`

---

## 🔧 Commandes utiles

```bash
# Arrêter le serveur
Ctrl + C

# Réactiver l'environnement virtuel
source venv/bin/activate

# Désactiver l'environnement
deactivate

# Voir les logs en temps réel
# (déjà affichés dans le terminal où Python tourne)

# Accéder à la documentation API
http://localhost:8000/docs

# Accéder aux logs des campagnes
# Fichiers: email_campaign_YYYYMMDD_HHMMSS.log
```

---

## 🧪 Test avec exemple

```bash
# 1. Démarrer le serveur
python main.py

# 2. Dans un autre terminal, testez l'API
curl -X POST "http://localhost:8000/test-smtp" \
  -H "Content-Type: application/json" \
  -d '{
    "server": "smtp.gmail.com",
    "port": 587,
    "email": "test@gmail.com",
    "password": "test-password"
  }'
```

---

## 🔐 Gmail - Configuration complète

### Étape 1 : Activer les apps moins sécurisées
1. Allez sur https://myaccount.google.com
2. Sécurité → Accès aux applications moins sécurisées

### Étape 2 : Créer un App Password
1. Allez sur https://myaccount.google.com/apppasswords
2. Sélectionnez "Mail" et "Windows Computer" (ou votre OS)
3. Copiez le mot de passe généré (16 caractères)

### Étape 3 : Utiliser dans l'app
- Email: votre.email@gmail.com
- Mot de passe: [Mot de passe généré]

---

## 🎯 Outlook - Configuration complète

1. Email: votre.email@outlook.com
2. Mot de passe: Votre mot de passe Outlook
3. Serveur: smtp-mail.outlook.com
4. Port: 587

---

## ⚠️ Problèmes courants

### "API connection refused"
```
→ Vérifiez que le serveur est lancé (python main.py)
→ Vérifiez le port 8000 n'est pas utilisé
```

### "SMTP Authentication failed"
```
→ Vérifiez email et mot de passe
→ Pour Gmail: utilisez un App Password
→ Assurez-vous que HTTPS est activé si nécessaire
```

### "Timeout connecting to server"
```
→ Vérifiez votre connexion Internet
→ Vérifiez le port SMTP (généralement 587)
→ Votre FAI peut bloquer les ports SMTP
```

### "Module not found"
```
→ Vérifiez l'environnement virtuel est activé
→ Réinstallez: pip install -r requirements.txt
```

---

## 📱 Accéder depuis un autre ordinateur

Si vous lancez le serveur sur une machine fixe:

```bash
# Éditer main.py et changer:
# host="0.0.0.0"  # Écoute sur tous les IPs

# Puis accéder depuis un autre PC:
http://IP_DE_VOTRE_MACHINE:8000
```

---

## 📚 Documentation complète

Consultez `README_FR.md` pour:
- Installation détaillée
- Guide complet d'utilisation
- Tous les endpoints API
- Troubleshooting avancé
- Améliorations futures

---

## 🎓 Prochaines étapes

1. **Tester avec un petit groupe** (5-10 emails)
2. **Consulter les logs** pour vérifier tout fonctionne
3. **Adapter le message** pour votre besoin
4. **Lancer la campagne complète**

---

**Besoin d'aide?** Consultez la documentation API: http://localhost:8000/docs
