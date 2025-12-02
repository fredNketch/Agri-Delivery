# API Documentation - Agri-Delivery Backend

## Base URL

```
https://YOUR_API_GATEWAY_URL/prod
```

## Authentification

Toutes les requêtes (sauf `/auth/login` et `/auth/register`) nécessitent un token JWT dans le header :

```
Authorization: Bearer <jwt_token>
```

## Endpoints

### POST /auth/login

Connexion utilisateur.

**Request Body:**
```json
{
  "email": "client@test.com",
  "password": "password"
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "user": {
      "id": "123",
      "name": "Client One",
      "email": "client@test.com",
      "role": "Client"
    },
    "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
  }
}
```

---

### POST /auth/register

Inscription utilisateur.

**Request Body:**
```json
{
  "name": "John Doe",
  "email": "user@example.com",
  "password": "password123",
  "role": "Client",
  "phone": "+1234567890"
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "user": {
      "id": "456",
      "name": "John Doe",
      "email": "user@example.com",
      "role": "Client"
    },
    "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
  }
}
```

---

### GET /deliveries/client

Récupérer les livraisons d'un client.

**Headers:**
- `Authorization: Bearer <token>`

**Query Parameters:**
- `status` (optional): Filter by status (Pending, InTransit, Delivered)

**Response:**
```json
{
  "success": true,
  "data": {
    "active_deliveries": [...],
    "past_deliveries": [...],
    "total": 5
  }
}
```

---

### GET /deliveries/driver

Récupérer les livraisons d'un livreur.

**Headers:**
- `Authorization: Bearer <token>`

**Query Parameters:**
- `include_pending` (optional): Include unassigned deliveries (true/false)

**Response:**
```json
{
  "success": true,
  "data": {
    "assigned_deliveries": [...],
    "pending_deliveries": [...],
    "total_assigned": 3
  }
}
```

---

### GET /deliveries/{id}

Récupérer une livraison par ID.

**Headers:**
- `Authorization: Bearer <token>`

**Response:**
```json
{
  "success": true,
  "data": {
    "delivery": {
      "id": "101",
      "client_id": "1",
      "driver_id": "2",
      "pickup_address": "Farm A, Route 66",
      "delivery_address": "123 Main St, City",
      "status": "InTransit",
      "order_details": "Vegetable Basket XL",
      ...
    }
  }
}
```

---

### POST /deliveries/create

Créer une nouvelle livraison (Client uniquement).

**Headers:**
- `Authorization: Bearer <token>`

**Request Body:**
```json
{
  "pickup_address": "Farm A, Route 66",
  "delivery_address": "123 Main St, City",
  "order_details": "Vegetable Basket XL"
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "delivery": {...}
  }
}
```

---

### POST /deliveries/start

Démarrer une livraison (Driver uniquement).

**Headers:**
- `Authorization: Bearer <token>`

**Request Body:**
```json
{
  "delivery_id": "101"
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "delivery": {...}
  }
}
```

---

### PUT /deliveries/update

Mettre à jour le statut d'une livraison.

**Headers:**
- `Authorization: Bearer <token>`

**Request Body:**
```json
{
  "delivery_id": "101",
  "status": "Arrived",
  "current_location": "48.8566,2.3522"
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "delivery": {...}
  }
}
```

---

### POST /deliveries/confirm

Confirmer une livraison avec photo de preuve.

**Headers:**
- `Authorization: Bearer <token>`

**Request Body:**
```json
{
  "delivery_id": "101",
  "proof_image_url": "https://s3.amazonaws.com/bucket/image.jpg"
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "delivery": {...}
  }
}
```

---

### POST /deliveries/rate

Noter une livraison.

**Headers:**
- `Authorization: Bearer <token>`

**Request Body:**
```json
{
  "delivery_id": "101",
  "rating": 5,
  "comment": "Excellent service!"
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "delivery": {...}
  }
}
```

---

### POST /storage/upload

Uploader une image de preuve vers S3.

**Headers:**
- `Authorization: Bearer <token>`

**Request Body:**
```json
{
  "delivery_id": "101",
  "image_base64": "base64_encoded_image_data",
  "content_type": "image/jpeg"
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "image_url": "https://bucket.s3.amazonaws.com/path/to/image.jpg"
  }
}
```

## Codes d'erreur

- `400`: Bad Request - Données invalides
- `401`: Unauthorized - Token manquant ou invalide
- `403`: Forbidden - Permissions insuffisantes
- `404`: Not Found - Ressource introuvable
- `409`: Conflict - Conflit (ex: email déjà utilisé)
- `500`: Internal Server Error - Erreur serveur

## Modèles de données

### User
```json
{
  "id": "string",
  "name": "string",
  "email": "string",
  "role": "Client" | "Driver",
  "phone": "string (optional)"
}
```

### Delivery
```json
{
  "id": "string",
  "client_id": "string",
  "driver_id": "string (optional)",
  "pickup_address": "string",
  "delivery_address": "string",
  "status": "Pending" | "InTransit" | "Arrived" | "Delivered",
  "current_location": "string (lat,long)",
  "order_details": "string",
  "client_name": "string",
  "client_phone": "string",
  "driver_phone": "string (optional)",
  "proof_image_url": "string (optional)",
  "rating": "number (1-5, optional)",
  "rating_comment": "string (optional)",
  "created_at": "ISO 8601 datetime",
  "updated_at": "ISO 8601 datetime"
}
```

