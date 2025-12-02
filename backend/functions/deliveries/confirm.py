"""
Lambda function pour confirmer une livraison avec photo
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
    Handler Lambda pour confirmer une livraison avec photo de preuve
    
    Event body:
    {
        "delivery_id": "123",
        "proof_image_url": "https://s3.amazonaws.com/bucket/image.jpg"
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
        
        # Vérifier que c'est un livreur
        if user_role != 'Driver':
            return error_response("Only drivers can confirm deliveries", 403)
        
        # Parser le body
        body = parse_event_body(event)
        
        # Valider les champs requis
        validation_error = validate_required_fields(body, ['delivery_id', 'proof_image_url'])
        if validation_error:
            return error_response(validation_error, 400)
        
        delivery_id = body['delivery_id']
        proof_image_url = body['proof_image_url']
        
        # Récupérer la livraison
        delivery = get_delivery_by_id(delivery_id)
        
        if not delivery:
            return error_response("Delivery not found", 404)
        
        # Vérifier que le livreur est assigné à cette livraison
        if delivery.driver_id != user_id:
            return error_response("You are not assigned to this delivery", 403)
        
        # Vérifier que la livraison peut être confirmée
        if delivery.status == DeliveryStatus.DELIVERED.value:
            return error_response("Delivery already confirmed", 400)
        
        # Mettre à jour la livraison
        updates = {
            'status': DeliveryStatus.DELIVERED.value,
            'proof_image_url': proof_image_url
        }
        
        if not update_delivery(delivery_id, updates):
            return error_response("Failed to confirm delivery", 500)
        
        # Récupérer la livraison mise à jour
        updated_delivery = get_delivery_by_id(delivery_id)
        
        return success_response({
            'delivery': updated_delivery.to_dict()
        }, "Delivery confirmed successfully")
        
    except Exception as e:
        print(f"Error confirming delivery: {str(e)}")
        return error_response(f"Internal server error: {str(e)}", 500)

