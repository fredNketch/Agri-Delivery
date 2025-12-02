"""
Lambda function pour l'authentification - Login
"""
import json
import sys
import os

# Ajouter le chemin shared au PYTHONPATH
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'shared'))

from shared.database import get_user_by_email, verify_password
from shared.utils import success_response, error_response, parse_event_body, generate_jwt_token
from shared.models import LoginRequest


def lambda_handler(event, context):
    """
    Handler Lambda pour la connexion utilisateur
    
    Event body:
    {
        "email": "user@example.com",
        "password": "password123"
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
        if 'email' not in body or 'password' not in body:
            return error_response("Email and password are required", 400)
        
        email = body['email']
        password = body['password']
        
        # Récupérer l'utilisateur
        user = get_user_by_email(email)
        if not user:
            return error_response("Invalid email or password", 401)
        
        # Vérifier le mot de passe
        if not verify_password(password, user.password_hash):
            return error_response("Invalid email or password", 401)
        
        # Générer le token JWT
        token = generate_jwt_token(user.id, user.email, user.role)
        
        # Retourner la réponse
        return success_response({
            'user': user.to_dict(),
            'token': token
        }, "Login successful")
        
    except Exception as e:
        print(f"Error in login: {str(e)}")
        return error_response(f"Internal server error: {str(e)}", 500)

