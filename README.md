# 📧 Email Marketing Manager

Application complète pour gérer vos campagnes d'email marketing en masse avec une interface web moderne et une API Python FastAPI robuste.

## ✨ Fonctionnalités principales

✅ **Configuration SMTP personnalisée**
- Presets: Gmail, Outlook, Yahoo, SendGrid
- Support de n'importe quel serveur SMTP
- Test de connexion intégré

✅ **Gestion des destinataires**
- Import Excel/CSV
- Saisie manuelle
- Colonnes: email, nom, prénom

✅ **Rédaction d'emails**
- Personnalisation: {{nom}}, {{prénom}}, {{email}}
- Support HTML
- Prévisualisation en direct

✅ **Envoi en masse**
- Envoi asynchrone (non-bloquant)
- Barre de progression temps réel
- Gestion des erreurs SMTP
- Logs détaillés

✅ **API REST documentée**
- Swagger UI interactive
- Endpoints asynchrones
- Validation complète

## 🚀 Installation rapide

### Prérequis
- Python 3.8+
- pip

### Installation (< 5 minutes)

**Linux/macOS:**
```bash
chmod +x install.sh
./install.sh
source venv/bin/activate
python main.py
```

**Windows:**
```cmd
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

### Accès à l'application
```
Interface: http://localhost:8000
API Docs: http://localhost:8000/docs
```

## 📖 Documentation

- **[QUICK_START.md](QUICK_START.md)** - Guide de démarrage (< 10 min)
- **[GUIDE_COMPLET.md](GUIDE_COMPLET.md)** - Guide exhaustif avec tous les détails
- **[README_FR.md](README_FR.md)** - Documentation complète (20 pages)
- **[RESUME_PROJET.md](RESUME_PROJET.md)** - Vue d'ensemble du projet

## 🎯 Utilisation

### 1. Configuration SMTP
```
Serveur: smtp.gmail.com
Port: 587
Email: votre.email@gmail.com
Mot de passe: [App Password]
```

### 2. Importer destinataires
Créez un fichier Excel avec colonnes: `email`, `nom`, `prénom`

### 3. Rédiger l'email
```
Bonjour {{prénom}} {{nom}},

Voici votre offre spéciale...

Cordialement,
L'équipe
```

### 4. Envoyer
Cliquez sur "🚀 Envoyer les emails" et suivez la progression

## 📡 API Endpoints

```http
POST /test-smtp                    # Tester SMTP
POST /send-campaign               # Lancer une campagne
GET /campaign-status/{campaign_id} # Statut de la campagne
GET /smtp-presets                 # Lister les presets
```

## 🐳 Déploiement

### Docker
```bash
docker-compose up -d
```

### Render/Heroku
```bash
git push heroku main
```

## 🔧 Technologies

- **Backend**: FastAPI, Uvicorn, Pydantic
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Email**: Python smtplib
- **Data**: Pandas (Excel/CSV)

## 📊 Exemple d'import Excel

| email | nom | prénom |
|-------|-----|--------|
| john@example.com | Dupont | Jean |
| marie@example.com | Martin | Marie |

## 🎓 Configuration SMTP par fournisseur

### Gmail
- Créer un [App Password](https://myaccount.google.com/apppasswords)
- Serveur: smtp.gmail.com, Port: 587

### Outlook
- Serveur: smtp-mail.outlook.com, Port: 587

### Yahoo
- Serveur: smtp.mail.yahoo.com, Port: 587

## 📝 Logs

Les résultats des campagnes sont sauvegardés dans:
```
email_campaign_YYYYMMDD_HHMMSS.log
```

## ⚠️ Troubleshooting

**"Cannot connect to server"**
→ Vérifiez que le serveur est lancé: `python main.py`

**"SMTP Authentication failed"**
→ Vérifiez email/mot de passe (utilisez App Password pour Gmail)

**"Module not found"**
→ Installez les dépendances: `pip install -r requirements.txt`

## 🔐 Sécurité

- Ne commitez jamais vos mots de passe
- Utilisez `.env` pour les secrets
- Testez avant de lancer
- Consultez les logs en cas d'erreur

## 🚀 Améliorations futures

- [ ] Base de données (PostgreSQL)
- [ ] Authentification utilisateur
- [ ] Historique des campagnes
- [ ] Templates d'emails
- [ ] Scheduling
- [ ] A/B testing
- [ ] Analytics

## 📞 Support

- Documentation API: http://localhost:8000/docs
- Issues: Consultez les logs
- Questions: Voir la documentation complète

## 📄 Licence

Ce projet est fourni à titre d'exemple.

## 🙏 Remerciements

Créé avec ❤️ pour les entrepreneurs et marketeurs.

---

**[▶️ Démarrage rapide](QUICK_START.md)** • **[📖 Documentation](README_FR.md)** • **[🎯 Guide complet](GUIDE_COMPLET.md)**
