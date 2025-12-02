# Agri-Delivery Backend - Serverless AWS Lambda

Backend serverless complet pour l'application Agri-Delivery utilisant AWS Lambda (Python), API Gateway, et DynamoDB.

## Architecture

```
┌─────────────┐
│  MAUI App   │
└──────┬──────┘
       │ HTTPS
       ▼
┌─────────────────┐
│  API Gateway    │
└──────┬──────────┘
       │
       ├──► /auth/login          → Lambda: auth_login
       ├──► /auth/register       → Lambda: auth_register
       ├──► /deliveries/client   → Lambda: deliveries_get_client
       ├──► /deliveries/driver   → Lambda: deliveries_get_driver
       ├──► /deliveries/{id}     → Lambda: deliveries_get_by_id
       ├──► /deliveries/start    → Lambda: deliveries_start
       ├──► /deliveries/update   → Lambda: deliveries_update_status
       ├──► /deliveries/confirm  → Lambda: deliveries_confirm
       └──► /deliveries/rate     → Lambda: deliveries_rate
       │
       ▼
┌─────────────────┐
│   DynamoDB      │
│  - users        │
│  - deliveries   │
└─────────────────┘
```

## Structure du projet

```
backend/
├── functions/
│   ├── auth/
│   │   ├── login.py
│   │   └── register.py
│   ├── deliveries/
│   │   ├── get_client.py
│   │   ├── get_driver.py
│   │   ├── get_by_id.py
│   │   ├── start.py
│   │   ├── update_status.py
│   │   ├── confirm.py
│   │   └── rate.py
│   └── shared/
│       ├── models.py
│       ├── database.py
│       └── utils.py
├── template.yaml          # AWS SAM template
├── requirements.txt
└── README.md
```

## Technologies

- **AWS Lambda** : Functions serverless Python 3.11
- **API Gateway** : REST API pour exposer les endpoints
- **DynamoDB** : Base de données NoSQL serverless
- **AWS SAM** : Infrastructure as Code
- **Python 3.11** : Langage de programmation

## Déploiement

```bash
# Installer AWS SAM CLI
# https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/install-sam-cli.html

# Build et déployer
sam build
sam deploy --guided

# Ou avec des paramètres spécifiques
sam deploy --stack-name agri-delivery-backend --region us-east-1
```

## Variables d'environnement

- `USERS_TABLE_NAME` : Nom de la table DynamoDB pour les utilisateurs
- `DELIVERIES_TABLE_NAME` : Nom de la table DynamoDB pour les livraisons
- `JWT_SECRET` : Secret pour signer les tokens JWT

## Endpoints API

### Authentification
- `POST /auth/login` - Connexion utilisateur
- `POST /auth/register` - Inscription utilisateur

### Livraisons
- `GET /deliveries/client` - Liste des livraisons client
- `GET /deliveries/driver` - Liste des livraisons livreur
- `GET /deliveries/{id}` - Détails d'une livraison
- `POST /deliveries/start` - Démarrer une livraison
- `PUT /deliveries/update` - Mettre à jour le statut
- `POST /deliveries/confirm` - Confirmer une livraison
- `POST /deliveries/rate` - Noter une livraison

