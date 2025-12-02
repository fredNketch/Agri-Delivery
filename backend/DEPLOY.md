# Guide de déploiement - Agri-Delivery Backend

## Prérequis

1. **AWS CLI** installé et configuré
   ```bash
   aws configure
   ```

2. **AWS SAM CLI** installé
   ```bash
   # Windows (avec Chocolatey)
   choco install aws-sam-cli
   
   # macOS
   brew install aws-sam-cli
   
   # Linux
   # Voir: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/install-sam-cli.html
   ```

3. **Python 3.11** installé

## Configuration

### 1. Créer le secret JWT dans AWS Systems Manager

```bash
aws ssm put-parameter \
  --name "/agri-delivery/jwt-secret" \
  --value "votre-secret-jwt-tres-securise-changez-moi" \
  --type "SecureString"
```

### 2. Configurer les variables d'environnement

Les variables sont définies dans `template.yaml` mais vous pouvez les modifier :
- `USERS_TABLE_NAME`: Nom de la table DynamoDB pour les utilisateurs
- `DELIVERIES_TABLE_NAME`: Nom de la table DynamoDB pour les livraisons
- `JWT_SECRET`: Secret pour signer les tokens JWT

## Déploiement

### Première fois (déploiement guidé)

```bash
cd backend
sam build
sam deploy --guided
```

Cela vous demandera :
- Stack Name: `agri-delivery-backend`
- AWS Region: `us-east-1` (ou votre région préférée)
- Confirm changes: `Y`
- Allow SAM CLI IAM role creation: `Y`
- Disable rollback: `N`
- Save arguments to configuration file: `Y`

### Déploiements suivants

```bash
sam build
sam deploy
```

## Vérification

Après le déploiement, vous obtiendrez l'URL de l'API dans les outputs :

```bash
aws cloudformation describe-stacks \
  --stack-name agri-delivery-backend \
  --query 'Stacks[0].Outputs[?OutputKey==`ApiUrl`].OutputValue' \
  --output text
```

## Test de l'API

### 1. Inscription

```bash
curl -X POST https://YOUR_API_URL/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Test User",
    "email": "test@example.com",
    "password": "password123",
    "role": "Client"
  }'
```

### 2. Connexion

```bash
curl -X POST https://YOUR_API_URL/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "password": "password123"
  }'
```

### 3. Récupérer les livraisons (avec token)

```bash
curl -X GET https://YOUR_API_URL/deliveries/client \
  -H "Authorization: Bearer YOUR_JWT_TOKEN"
```

## Intégration avec MAUI

Mettre à jour les services dans votre application MAUI pour utiliser l'API :

```csharp
// Dans AuthService.cs
private const string API_BASE_URL = "https://YOUR_API_URL";

public async Task<User> LoginAsync(string email, string password)
{
    var client = new HttpClient();
    var response = await client.PostAsJsonAsync($"{API_BASE_URL}/auth/login", new { email, password });
    // ... traiter la réponse
}
```

## Coûts estimés

- **Lambda**: Gratuit jusqu'à 1M de requêtes/mois
- **API Gateway**: Gratuit jusqu'à 1M d'appels/mois
- **DynamoDB**: Pay-per-request, très économique pour petites/moyennes applications

## Monitoring

- **CloudWatch Logs**: Logs automatiques de toutes les Lambda functions
- **CloudWatch Metrics**: Métriques de performance
- **X-Ray**: Tracing distribué (optionnel)

## Mise à jour

Pour mettre à jour le backend :

```bash
sam build
sam deploy
```

Les changements seront déployés sans interruption de service.

