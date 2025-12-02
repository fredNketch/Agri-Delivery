"""
Lambda function pour récupérer les livraisons d'un livreur
"""
import json
import sys
import os

# Ajouter le chemin shared au PYTHONPATH
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'shared'))

from shared.database import get_deliveries_by_driver, get_pending_deliveries
from shared.utils import success_response, error_response, get_user_from_event
from shared.models import DeliveryStatus


def lambda_handler(event, context):
    """
    Handler Lambda pour récupérer les livraisons d'un livreur
    
    Headers:
    Authorization: Bearer <jwt_token>
    
    Query Parameters:
    - include_pending: (optional) Include unassigned deliveries (true/false)
    
    Response:
    {
        "success": true,
        "data": {
            "assigned_deliveries": [...],
            "pending_deliveries": [...] (if include_pending=true)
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
        
        # Vérifier que c'est un livreur
        if user_role != 'Driver':
            return error_response("Only drivers can access this endpoint", 403)
        
        # Récupérer les livraisons assignées
        assigned_deliveries = get_deliveries_by_driver(user_id)
        
        # Filtrer les livraisons non livrées
        active_deliveries = [d.to_dict() for d in assigned_deliveries if d.status != DeliveryStatus.DELIVERED.value]
        
        # Récupérer les livraisons en attente si demandé
        query_params = event.get('queryStringParameters') or {}
        include_pending = query_params.get('include_pending', 'false').lower() == 'true'
        
        pending_deliveries = []
        if include_pending:
            pending = get_pending_deliveries()
            pending_deliveries = [d.to_dict() for d in pending]
        
        return success_response({
            'assigned_deliveries': active_deliveries,
            'pending_deliveries': pending_deliveries,
            'total_assigned': len(active_deliveries)
        })
        
    except Exception as e:
        print(f"Error getting driver deliveries: {str(e)}")
        return error_response(f"Internal server error: {str(e)}", 500)

