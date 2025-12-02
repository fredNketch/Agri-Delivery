"""
Lambda function pour noter une livraison
"""
import json
import sys
import os

# Ajouter le chemin shared au PYTHONPATH
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'shared'))

from shared.database import get_delivery_by_id, update_delivery
from shared.utils import success_response, error_response, get_user_from_event, parse_event_body, validate_required_fields
from shared.models import DeliveryStatus


def lambda_handler(event, context):
    """
    Handler Lambda pour noter une livraison
    
    Event body:
    {
        "delivery_id": "123",
        "rating": 5,
        "comment": "Excellent service!" (optional)
    }
    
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
        
        # Vérifier que c'est un client
        if user_role != 'Client':
            return error_response("Only clients can rate deliveries", 403)
        
        # Parser le body
        body = parse_event_body(event)
        
        # Valider les champs requis
        validation_error = validate_required_fields(body, ['delivery_id', 'rating'])
        if validation_error:
            return error_response(validation_error, 400)
        
        delivery_id = body['delivery_id']
        rating = body['rating']
        comment = body.get('comment')
        
        # Valider la note (1-5)
        if not isinstance(rating, int) or rating < 1 or rating > 5:
            return error_response("Rating must be an integer between 1 and 5", 400)
        
        # Récupérer la livraison
        delivery = get_delivery_by_id(delivery_id)
        
        if not delivery:
            return error_response("Delivery not found", 404)
        
        # Vérifier que c'est la livraison du client
        if delivery.client_id != user_id:
            return error_response("This is not your delivery", 403)
        
        # Vérifier que la livraison est livrée
        if delivery.status != DeliveryStatus.DELIVERED.value:
            return error_response("Can only rate delivered deliveries", 400)
        
        # Mettre à jour la livraison avec la note
        updates = {
            'rating': rating
        }
        if comment:
            updates['rating_comment'] = comment
        
        if not update_delivery(delivery_id, updates):
            return error_response("Failed to rate delivery", 500)
        
        # Récupérer la livraison mise à jour
        updated_delivery = get_delivery_by_id(delivery_id)
        
        return success_response({
            'delivery': updated_delivery.to_dict()
        }, "Delivery rated successfully")
        
    except Exception as e:
        print(f"Error rating delivery: {str(e)}")
        return error_response(f"Internal server error: {str(e)}", 500)

