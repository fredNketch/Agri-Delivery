"""
Utilitaires partagés pour les Lambda functions
"""
import json
import hashlib
import hmac
import base64
import os
from typing import Dict, Any, Optional
from datetime import datetime, timedelta


JWT_SECRET = os.environ.get('JWT_SECRET', 'your-secret-key-change-in-production')


def create_response(status_code: int, body: Dict[str, Any], headers: Optional[Dict[str, str]] = None) -> Dict[str, Any]:
    """Créer une réponse HTTP standardisée pour API Gateway"""
    default_headers = {
        'Content-Type': 'application/json',
        'Access-Control-Allow-Origin': '*',
        'Access-Control-Allow-Headers': 'Content-Type,Authorization',
        'Access-Control-Allow-Methods': 'GET,POST,PUT,DELETE,OPTIONS'
    }
    
    if headers:
        default_headers.update(headers)
    
    return {
        'statusCode': status_code,
        'headers': default_headers,
        'body': json.dumps(body, default=str)
    }


def success_response(data: Dict[str, Any], message: Optional[str] = None) -> Dict[str, Any]:
    """Créer une réponse de succès"""
    body = {'success': True, 'data': data}
    if message:
        body['message'] = message
    return create_response(200, body)


def error_response(message: str, status_code: int = 400, error_code: Optional[str] = None) -> Dict[str, Any]:
    """Créer une réponse d'erreur"""
    body = {'success': False, 'error': message}
    if error_code:
        body['error_code'] = error_code
    return create_response(status_code, body)


def parse_event_body(event: Dict[str, Any]) -> Dict[str, Any]:
    """Parser le body de l'événement API Gateway"""
    if 'body' not in event:
        return {}
    
    body = event['body']
    if isinstance(body, str):
        try:
            return json.loads(body)
        except json.JSONDecodeError:
            return {}
    return body


def hash_password(password: str) -> str:
    """Hasher un mot de passe avec SHA-256"""
    return hashlib.sha256(password.encode()).hexdigest()


def verify_password(password: str, password_hash: str) -> bool:
    """Vérifier un mot de passe"""
    return hash_password(password) == password_hash


def generate_jwt_token(user_id: str, email: str, role: str) -> str:
    """Générer un token JWT simple (pour production, utiliser une librairie JWT complète)"""
    header = {
        'alg': 'HS256',
        'typ': 'JWT'
    }
    
    payload = {
        'user_id': user_id,
        'email': email,
        'role': role,
        'exp': (datetime.utcnow() + timedelta(days=7)).timestamp()
    }
    
    # Encoder header et payload
    header_encoded = base64.urlsafe_b64encode(json.dumps(header).encode()).decode().rstrip('=')
    payload_encoded = base64.urlsafe_b64encode(json.dumps(payload).encode()).decode().rstrip('=')
    
    # Créer la signature
    message = f"{header_encoded}.{payload_encoded}"
    signature = hmac.new(
        JWT_SECRET.encode(),
        message.encode(),
        hashlib.sha256
    ).digest()
    signature_encoded = base64.urlsafe_b64encode(signature).decode().rstrip('=')
    
    return f"{header_encoded}.{payload_encoded}.{signature_encoded}"


def verify_jwt_token(token: str) -> Optional[Dict[str, Any]]:
    """Vérifier un token JWT"""
    try:
        parts = token.split('.')
        if len(parts) != 3:
            return None
        
        header_encoded, payload_encoded, signature_encoded = parts
        
        # Vérifier la signature
        message = f"{header_encoded}.{payload_encoded}"
        expected_signature = hmac.new(
            JWT_SECRET.encode(),
            message.encode(),
            hashlib.sha256
        ).digest()
        expected_signature_encoded = base64.urlsafe_b64encode(expected_signature).decode().rstrip('=')
        
        if signature_encoded != expected_signature_encoded:
            return None
        
        # Décoder le payload
        payload_json = base64.urlsafe_b64decode(payload_encoded + '==')
        payload = json.loads(payload_json)
        
        # Vérifier l'expiration
        if payload.get('exp', 0) < datetime.utcnow().timestamp():
            return None
        
        return payload
    except Exception as e:
        print(f"Error verifying token: {e}")
        return None


def get_user_from_event(event: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    """Extraire les informations utilisateur depuis l'événement (via JWT ou API Gateway authorizer)"""
    # Vérifier si l'utilisateur est dans l'événement (via API Gateway authorizer)
    if 'requestContext' in event and 'authorizer' in event['requestContext']:
        return event['requestContext']['authorizer'].get('claims', {})
    
    # Sinon, vérifier le header Authorization
    headers = event.get('headers', {})
    auth_header = headers.get('Authorization') or headers.get('authorization')
    
    if auth_header and auth_header.startswith('Bearer '):
        token = auth_header.replace('Bearer ', '')
        return verify_jwt_token(token)
    
    return None


def validate_required_fields(data: Dict[str, Any], required_fields: List[str]) -> Optional[str]:
    """Valider que tous les champs requis sont présents"""
    missing_fields = [field for field in required_fields if field not in data or not data[field]]
    if missing_fields:
        return f"Missing required fields: {', '.join(missing_fields)}"
    return None

