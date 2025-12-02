"""
Lambda function pour récupérer une livraison par ID
"""
import json
import sys
import os

# Ajouter le chemin shared au PYTHONPATH
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'shared'))

from shared.database import get_delivery_by_id
from shared.utils import success_response, error_response, get_user_from_event


def lambda_handler(event, context):
    """
    Handler Lambda pour récupérer une livraison par ID
    
    Path Parameters:
    - delivery_id: ID de la livraison
    
    Headers:
    Authorization: Bearer <jwt_token>
    
    Response:
    {
        "success": true,
        "data": {
            "delivery": {...}
        }
    }
    """
    try:
        # Récupérer l'utilisateur depuis le token
        user_info = get_user_from_event(event)
        if not user_info:
            return error_response("Unauthorized", 401)
        
        user_id = user_info.get('user_id')
        user_role = user_info.get('role')
        
        # Récupérer l'ID depuis les path parameters
        path_params = event.get('pathParameters') or {}
        delivery_id = path_params.get('id')
        
        if not delivery_id:
            return error_response("Delivery ID is required", 400)
        
        # Récupérer la livraison
        delivery = get_delivery_by_id(delivery_id)
        
        if not delivery:
            return error_response("Delivery not found", 404)
        
        # Vérifier les permissions (client ou livreur assigné)
        if user_role == 'Client' and delivery.client_id != user_id:
            return error_response("Access denied", 403)
        
        if user_role == 'Driver' and delivery.driver_id != user_id:
            return error_response("Access denied", 403)
        
        return success_response({
            'delivery': delivery.to_dict()
        })
        
    except Exception as e:
        print(f"Error getting delivery: {str(e)}")
        return error_response(f"Internal server error: {str(e)}", 500)

