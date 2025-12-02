"""
Lambda function pour l'authentification - Register
"""
import json
import sys
import os
import uuid

# Ajouter le chemin shared au PYTHONPATH
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'shared'))

from shared.database import get_user_by_email, create_user
from shared.utils import success_response, error_response, parse_event_body, generate_jwt_token, hash_password, validate_required_fields
from shared.models import User, UserRole, RegisterRequest


def lambda_handler(event, context):
    """
    Handler Lambda pour l'inscription utilisateur
    
    Event body:
    {
        "name": "John Doe",
        "email": "user@example.com",
        "password": "password123",
        "role": "Client",
        "phone": "+1234567890" (optional)
    }
    
    Response:
    {
        "success": true,
        "data": {
            "user": {
                "id": "123",
                "name": "John Doe",
                "email": "user@example.com",
                "role": "Client"
            },
            "token": "jwt_token_here"
        }
    }
    """
    try:
        # Parser le body
        body = parse_event_body(event)
        
        # Valider les champs requis
        required_fields = ['name', 'email', 'password', 'role']
        validation_error = validate_required_fields(body, required_fields)
        if validation_error:
            return error_response(validation_error, 400)
        
        name = body['name']
        email = body['email']
        password = body['password']
        role = body['role']
        phone = body.get('phone')
        
        # Valider le rôle
        if role not in [UserRole.CLIENT.value, UserRole.DRIVER.value]:
            return error_response(f"Invalid role. Must be '{UserRole.CLIENT.value}' or '{UserRole.DRIVER.value}'", 400)
        
        # Vérifier si l'email existe déjà
        existing_user = get_user_by_email(email)
        if existing_user:
            return error_response("Email already registered", 409)
        
        # Créer le nouvel utilisateur
        user_id = str(uuid.uuid4())
        password_hash = hash_password(password)
        
        user = User(
            id=user_id,
            name=name,
            email=email,
            role=role,
            password_hash=password_hash,
            phone=phone
        )
        
        # Sauvegarder dans DynamoDB
        if not create_user(user):
            return error_response("Failed to create user", 500)
        
        # Générer le token JWT
        token = generate_jwt_token(user.id, user.email, user.role)
        
        # Retourner la réponse
        return success_response({
            'user': user.to_dict(),
            'token': token
        }, "Registration successful")
        
    except Exception as e:
        print(f"Error in register: {str(e)}")
        return error_response(f"Internal server error: {str(e)}", 500)

