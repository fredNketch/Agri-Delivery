"""
Lambda function pour créer une nouvelle livraison (pour les clients)
"""
import json
import sys
import os
import uuid

# Ajouter le chemin shared au PYTHONPATH
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'shared'))

from shared.database import create_delivery, get_user_by_id
from shared.utils import success_response, error_response, get_user_from_event, parse_event_body, validate_required_fields
from shared.models import Delivery, DeliveryStatus


def lambda_handler(event, context):
    """
    Handler Lambda pour créer une nouvelle livraison
    
    Event body:
    {
        "pickup_address": "Farm A, Route 66",
        "delivery_address": "123 Main St, City",
        "order_details": "Vegetable Basket XL"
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
            return error_response("Only clients can create deliveries", 403)
        
        # Parser le body
        body = parse_event_body(event)
        
        # Valider les champs requis
        validation_error = validate_required_fields(body, ['pickup_address', 'delivery_address', 'order_details'])
        if validation_error:
            return error_response(validation_error, 400)
        
        pickup_address = body['pickup_address']
        delivery_address = body['delivery_address']
        order_details = body['order_details']
        
        # Récupérer les informations du client
        client = get_user_by_id(user_id)
        if not client:
            return error_response("User not found", 404)
        
        # Créer la livraison
        delivery_id = str(uuid.uuid4())
        delivery = Delivery(
            id=delivery_id,
            client_id=user_id,
            driver_id=None,
            pickup_address=pickup_address,
            delivery_address=delivery_address,
            status=DeliveryStatus.PENDING.value,
            order_details=order_details,
            client_name=client.name,
            client_phone=client.phone or ""
        )
        
        # Sauvegarder dans DynamoDB
        if not create_delivery(delivery):
            return error_response("Failed to create delivery", 500)
        
        return success_response({
            'delivery': delivery.to_dict()
        }, "Delivery created successfully")
        
    except Exception as e:
        print(f"Error creating delivery: {str(e)}")
        return error_response(f"Internal server error: {str(e)}", 500)

