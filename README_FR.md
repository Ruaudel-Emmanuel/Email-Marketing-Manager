# 📧 Email Marketing Manager - FastAPI Integration

Une application complète pour gérer vos campagnes d'email marketing avec une interface web moderne et une API Python FastAPI robuste.

## 🎯 Fonctionnalités

### 1️⃣ Configuration SMTP
- **Présets prédéfinis** : Gmail, Outlook, Yahoo Mail
- **Configuration personnalisée** : Support de n'importe quel serveur SMTP
- **Test de connexion** : Vérifiez votre configuration avant d'envoyer

### 2️⃣ Gestion des destinataires
- **Import Excel/CSV** : Colonnes supportées: `email`, `nom`, `prénom`
- **Saisie manuelle** : Ajoutez des destinataires directement dans l'interface
- **Aperçu en temps réel** : Visualisez les destinataires importés

### 3️⃣ Rédaction d'emails
- **Personnalisation** : Utilisez `{{nom}}`, `{{prénom}}`, `{{email}}` dans le message
- **Support HTML** : Formatage riche des emails
- **Prévisualisation** : Voyez l'aperçu avec un destinataire exemple

### 🚀 Envoi en masse
- **API asynchrone** : Envois non-bloquants avec barre de progression
- **Gestion des erreurs** : Logs détaillés de chaque envoi
- **Résultats en temps réel** : Suivi de la campagne en direct

---

## 📦 Installation

### Prérequis
- Python 3.8+
- pip (gestionnaire de paquets Python)

### Étapes d'installation

#### 1. Cloner le projet
```bash
git clone <votre-repo>
cd email-marketing-manager
```

#### 2. Créer un environnement virtuel (optionnel mais recommandé)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

#### 3. Installer les dépendances
```bash
pip install -r requirements.txt
```

---

## 🚀 Démarrage

### Lancer le serveur FastAPI
```bash
python main.py
```

Vous verrez cet message :
```
============================================================
📧 EMAIL MARKETING MANAGER - FASTAPI SERVER
============================================================

✅ API en cours de démarrage...
📍 URL locale: http://localhost:8000
📖 Documentation: http://localhost:8000/docs
🔄 Swagger UI: http://localhost:8000/redoc

============================================================
```

### Accéder à l'interface web

Ouvrez votre navigateur et allez à :
- **Interface Web** : http://localhost:8000
- **Documentation API** : http://localhost:8000/docs
- **Alternative (ReDoc)** : http://localhost:8000/redoc

---

## 📖 Guide d'utilisation

### Étape 1 : Configurer SMTP

1. **Sélectionnez un preset** (Gmail, Outlook, Yahoo, ou Custom)
2. **Entrez vos identifiants** :
   - Email de l'expéditeur
   - Mot de passe d'application
   - Nom de l'expéditeur (optionnel)
3. **Testez la configuration** avec le bouton "🔍 Tester la config"

#### ⚠️ Paramètres SMTP courants

**Gmail**
```
Serveur: smtp.gmail.com
Port: 587
Email: votre.email@gmail.com
Mot de passe: Mot de passe d'application (App Password)
```

**Outlook / Microsoft 365**
```
Serveur: smtp-mail.outlook.com
Port: 587
Email: votre.email@outlook.com
Mot de passe: Votre mot de passe Outlook
```

**Yahoo Mail**
```
Serveur: smtp.mail.yahoo.com
Port: 587
Email: votre.email@yahoo.com
Mot de passe: Mot de passe Yahoo
```

### Étape 2 : Importer les destinataires

**Option A : Import de fichier**
1. Cliquez sur "📁 Cliquez pour sélectionner un fichier"
2. Sélectionnez un fichier Excel (.xlsx, .xls) ou CSV (.csv)
3. Les colonnes doivent contenir : `email`, `nom`, `prénom`

**Format Excel attendu :**
```
| email                    | nom      | prénom |
|--------------------------|----------|--------|
| jean.dupont@example.com  | Dupont   | Jean   |
| marie.martin@example.com | Martin   | Marie  |
```

**Option B : Saisie manuelle**
1. Cliquez sur "➕ Ajouter un destinataire"
2. Remplissez email, nom et prénom
3. Cliquez sur "❌" pour supprimer une ligne

### Étape 3 : Rédiger l'email

1. **Entrez l'objet** : ex. "Offre exclusive -20% valable jusqu'au 25/12"
2. **Rédigez le message** : 
   ```
   Bonjour {{prénom}} {{nom}},
   
   Nous sommes heureux de vous proposer une offre exclusive !
   
   Cordialement,
   L'équipe Marketing
   ```
3. **Cliquez sur "👁️ Prévisualiser"** pour voir le rendu

### Étape 4 : Envoyer la campagne

1. **Validez la configuration** : Cliquez sur "✅ Valider la configuration"
2. **Lancez l'envoi** : Cliquez sur "🚀 Envoyer les emails"
3. **Suivez la progression** : La barre de progression montre l'avancement
4. **Consultez les résultats** : Un tableau détaillé affiche les statuts

---

## 📡 API Endpoints

### Test SMTP
```http
POST /test-smtp
Content-Type: application/json

{
  "server": "smtp.gmail.com",
  "port": 587,
  "email": "user@gmail.com",
  "password": "app-password",
  "name": "Mon Entreprise"
}
```

### Envoyer une campagne (asynchrone)
```http
POST /send-campaign
Content-Type: application/json

{
  "smtp_config": {
    "server": "smtp.gmail.com",
    "port": 587,
    "email": "user@gmail.com",
    "password": "app-password",
    "name": "Mon Entreprise"
  },
  "recipients": [
    {
      "email": "recipient@example.com",
      "nom": "Dupont",
      "prénom": "Jean"
    }
  ],
  "subject": "Mon sujet",
  "message": "Bonjour {{prénom}} {{nom}}, ..."
}
```

**Réponse:**
```json
{
  "campaign_id": "campaign_1",
  "message": "Campagne lancée avec 100 destinataire(s)",
  "status_url": "/campaign-status/campaign_1"
}
```

### Récupérer le statut
```http
GET /campaign-status/campaign_1
```

**Réponse:**
```json
{
  "campaign_id": "campaign_1",
  "total": 100,
  "sent": 45,
  "failed": 2,
  "status": "in_progress",
  "progress": "45/100",
  "percentage": 45
}
```

### Envoyer une campagne (synchrone)
```http
POST /send-campaign-sync
```
*Similaire à /send-campaign mais bloquant (max 100 destinataires)*

---

## 📊 Format des fichiers d'import

### Excel (.xlsx, .xls)
Les colonnes obligatoires sont : `email`, `nom`, `prénom`

| email                   | nom    | prénom |
|-------------------------|--------|--------|
| alice@example.com      | Alice  | Martin |
| bob@example.com        | Bob    | Durand |

### CSV (.csv)
```csv
email,nom,prénom
alice@example.com,Alice,Martin
bob@example.com,Bob,Durand
```

---

## 📝 Exemples de personnalisation

### Message simple
```
Bonjour {{prénom}},

Vous recevez cette offre en tant que client fidèle.

Cordialement,
L'équipe
```

### Avec HTML
```html
<h2>Bienvenue {{prénom}} {{nom}}!</h2>

<p>Nous vous proposons une offre spéciale:</p>
<ul>
  <li>-20% sur tous les produits</li>
  <li>Livraison gratuite</li>
  <li>Support prioritaire</li>
</ul>

<p>Email reçu par: {{email}}</p>
```

---

## 🔧 Troubleshooting

### Erreur : "Erreur d'authentification SMTP"
- Vérifiez votre email et mot de passe
- Pour Gmail : Utilisez un "App Password" (https://myaccount.google.com/apppasswords)
- Assurez-vous que les accès externes sont autorisés

### Erreur : "Impossible de se connecter au serveur SMTP"
- Vérifiez le serveur SMTP et le port
- Vérifiez votre connexion Internet
- Certains FAI bloquent le port 587 (essayez le port 25 ou 465)

### Les emails ne sont pas envoyés
- Vérifiez que la configuration SMTP est valide
- Consultez les logs dans le fichier `email_campaign_YYYYMMDD_HHMMSS.log`
- Vérifiez que les destinataires ont des adresses email valides

### CORS Error (lors de l'utilisation via une autre application)
- C'est normal, l'API accepte toutes les origines pour le développement
- En production, modifiez `allow_origins` dans `main.py`

---

## 📂 Structure du projet

```
email-marketing-manager/
├── main.py                 # API FastAPI
├── index_v2.html          # Interface web
├── requirements.txt       # Dépendances Python
├── README_FR.md           # Ce fichier
├── config.json            # Configuration (optionnel)
├── recipients.xlsx        # Exemple de destinataires
├── email_campaign_*.log   # Logs des campagnes
└── template.html          # Template email exemple
```

---

## 🔐 Sécurité

### Bonnes pratiques
- ❌ **Ne commitez jamais** vos identifiants SMTP sur GitHub
- ✅ **Utilisez des variables d'environnement** en production
- ✅ **Utilisez HTTPS** pour votre API en production
- ✅ **Limitez l'accès CORS** en production

### Variables d'environnement (optionnel)
```bash
export SMTP_SERVER=smtp.gmail.com
export SMTP_PORT=587
export SMTP_EMAIL=your.email@gmail.com
export SMTP_PASSWORD=your-app-password
```

---

## 🐛 Logs

Les campagnes génèrent des fichiers log :
```
email_campaign_20231217_143022.log
```

Contenu du log :
```
=== RAPPORT DE CAMPAGNE ===
Date: 2023-12-17 14:30:22
Total: 100
Envoyés: 98
Échoués: 2

=== DÉTAILS ===

[1/100] ✅ OK
  Email: alice@example.com
  Message: Email envoyé avec succès à alice@example.com
```

---

## 📞 Support

### API Documentation
- Documentation interactive : http://localhost:8000/docs
- Alternative ReDoc : http://localhost:8000/redoc

### Ressources
- FastAPI : https://fastapi.tiangolo.com
- Pydantic : https://docs.pydantic.dev
- SMTP Python : https://docs.python.org/3/library/smtplib.html

---

## 📄 Licence

Ce projet est fourni à titre d'exemple.

---

## 🚀 Améliorations futures

- [ ] Authentification utilisateur
- [ ] Stockage des campagnes en base de données
- [ ] Modèles d'emails préconfigurés
- [ ] Planification des campagnes (scheduling)
- [ ] Analytics et tracking des opens/clicks
- [ ] Support des pièces jointes
- [ ] A/B testing
- [ ] Interface web moderne (React/Vue)

---

**Créé avec ❤️ pour les entrepreneurs et marketeurs**
