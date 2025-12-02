"""
Lambda function pour démarrer une livraison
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
    Handler Lambda pour démarrer une livraison
    
    Event body:
    {
        "delivery_id": "123"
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
            return error_response("Only drivers can start deliveries", 403)
        
        # Parser le body
        body = parse_event_body(event)
        
        # Valider les champs requis
        validation_error = validate_required_fields(body, ['delivery_id'])
        if validation_error:
            return error_response(validation_error, 400)
        
        delivery_id = body['delivery_id']
        
        # Récupérer la livraison
        delivery = get_delivery_by_id(delivery_id)
        
        if not delivery:
            return error_response("Delivery not found", 404)
        
        # Vérifier que la livraison n'est pas déjà assignée à un autre livreur
        if delivery.driver_id and delivery.driver_id != user_id:
            return error_response("Delivery already assigned to another driver", 409)
        
        # Vérifier que la livraison est en attente
        if delivery.status != DeliveryStatus.PENDING.value:
            return error_response(f"Delivery cannot be started. Current status: {delivery.status}", 400)
        
        # Assigner le livreur et mettre à jour le statut
        updates = {
            'driver_id': user_id,
            'status': DeliveryStatus.IN_TRANSIT.value
        }
        
        # Récupérer le numéro de téléphone du livreur depuis la base de données
        from shared.database import get_user_by_id
        driver = get_user_by_id(user_id)
        if driver and driver.phone:
            updates['driver_phone'] = driver.phone
        
        if not update_delivery(delivery_id, updates):
            return error_response("Failed to start delivery", 500)
        
        # Récupérer la livraison mise à jour
        updated_delivery = get_delivery_by_id(delivery_id)
        
        return success_response({
            'delivery': updated_delivery.to_dict()
        }, "Delivery started successfully")
        
    except Exception as e:
        print(f"Error starting delivery: {str(e)}")
        return error_response(f"Internal server error: {str(e)}", 500)

