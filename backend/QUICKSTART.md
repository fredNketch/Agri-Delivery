# Quick Start - Agri-Delivery Backend

## Installation rapide

### 1. Prérequis

```bash
# Installer AWS CLI
# https://aws.amazon.com/cli/

# Installer AWS SAM CLI
# https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/install-sam-cli.html

# Vérifier l'installation
aws --version
sam --version
```

### 2. Configuration AWS

```bash
aws configure
# Entrer votre Access Key ID
# Entrer votre Secret Access Key
# Région: us-east-1 (ou votre région préférée)
```

### 3. Créer le secret JWT

```bash
aws ssm put-parameter \
  --name "/agri-delivery/jwt-secret" \
  --value "votre-secret-jwt-changez-moi-en-production" \
  --type "SecureString" \
  --region us-east-1
```

### 4. Déployer le backend

```bash
cd backend
sam build
sam deploy --guided
```

Lors du premier déploiement guidé :
- Stack Name: `agri-delivery-backend`
- Region: `us-east-1`
- Confirm changes: `Y`
- Allow SAM CLI IAM role creation: `Y`

### 5. Récupérer l'URL de l'API

Après le déploiement, l'URL sera affichée dans les outputs. Vous pouvez aussi la récupérer avec :

```bash
aws cloudformation describe-stacks \
  --stack-name agri-delivery-backend \
  --query 'Stacks[0].Outputs[?OutputKey==`ApiUrl`].OutputValue' \
  --output text
```

### 6. Tester l'API

```bash
# Inscription
curl -X POST https://YOUR_API_URL/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Test User",
    "email": "test@example.com",
    "password": "password123",
    "role": "Client"
  }'

# Connexion
curl -X POST https://YOUR_API_URL/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "password": "password123"
  }'
```

## Structure du projet

```
backend/
├── functions/
│   ├── auth/
│   │   ├── login.py          # POST /auth/login
│   │   └── register.py       # POST /auth/register
│   ├── deliveries/
│   │   ├── get_client.py     # GET /deliveries/client
│   │   ├── get_driver.py     # GET /deliveries/driver
│   │   ├── get_by_id.py      # GET /deliveries/{id}
│   │   ├── create.py         # POST /deliveries/create
│   │   ├── start.py          # POST /deliveries/start
│   │   ├── update_status.py  # PUT /deliveries/update
│   │   ├── confirm.py        # POST /deliveries/confirm
│   │   └── rate.py           # POST /deliveries/rate
│   ├── storage/
│   │   └── upload_image.py   # POST /storage/upload
│   └── shared/
│       ├── models.py         # Modèles de données
│       ├── database.py       # Opérations DynamoDB
│       └── utils.py          # Utilitaires (JWT, responses)
├── template.yaml             # AWS SAM template
├── requirements.txt          # Dépendances Python
├── samconfig.toml           # Configuration SAM
└── README.md               # Documentation complète
```

## Fonctionnalités implémentées

✅ Authentification (Login/Register avec JWT)
✅ Gestion des livraisons (CRUD complet)
✅ Assignation de livreurs
✅ Suivi de statut (Pending → InTransit → Arrived → Delivered)
✅ Upload d'images de preuve (S3)
✅ Système de notation
✅ Permissions par rôle (Client/Driver)
✅ Base de données DynamoDB avec index
✅ API Gateway REST avec CORS

## Prochaines étapes

1. **Intégrer avec MAUI** : Voir `INTEGRATION.md`
2. **Configurer S3** : Le bucket est créé automatiquement
3. **Ajouter des tests** : Créer des tests unitaires pour les Lambda
4. **Monitoring** : Configurer CloudWatch Alarms
5. **CI/CD** : Configurer GitHub Actions ou AWS CodePipeline

## Support

Pour plus d'informations :
- `README.md` - Documentation complète
- `API.md` - Documentation de l'API
- `DEPLOY.md` - Guide de déploiement détaillé
- `INTEGRATION.md` - Guide d'intégration MAUI

