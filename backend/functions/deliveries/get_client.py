"""
Lambda function pour récupérer les livraisons d'un client
"""
import json
import sys
import os

# Ajouter le chemin shared au PYTHONPATH
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'shared'))

from shared.database import get_deliveries_by_client
from shared.utils import success_response, error_response, get_user_from_event
from shared.models import DeliveryStatus


def lambda_handler(event, context):
    """
    Handler Lambda pour récupérer les livraisons d'un client
    
    Headers:
    Authorization: Bearer <jwt_token>
    
    Query Parameters:
    - status: (optional) Filter by status (Pending, InTransit, Delivered)
    
    Response:
    {
        "success": true,
        "data": {
            "deliveries": [...]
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
        
        # Vérifier que c'est un client
        if user_role != 'Client':
            return error_response("Only clients can access this endpoint", 403)
        
        # Récupérer les livraisons
        deliveries = get_deliveries_by_client(user_id)
        
        # Filtrer par statut si demandé
        query_params = event.get('queryStringParameters') or {}
        status_filter = query_params.get('status')
        
        if status_filter:
            deliveries = [d for d in deliveries if d.status == status_filter]
        
        # Séparer les livraisons actives et passées
        active_deliveries = [d.to_dict() for d in deliveries if d.status != DeliveryStatus.DELIVERED.value]
        past_deliveries = [d.to_dict() for d in deliveries if d.status == DeliveryStatus.DELIVERED.value]
        
        return success_response({
            'active_deliveries': active_deliveries,
            'past_deliveries': past_deliveries,
            'total': len(deliveries)
        })
        
    except Exception as e:
        print(f"Error getting client deliveries: {str(e)}")
        return error_response(f"Internal server error: {str(e)}", 500)

