"""
Gestion de la base de données DynamoDB
"""
import os
import json
import boto3
from botocore.exceptions import ClientError
from typing import Optional, List, Dict, Any
from decimal import Decimal
from .models import User, Delivery, DeliveryStatus


# Tables DynamoDB
USERS_TABLE = os.environ.get('USERS_TABLE_NAME', 'agri-delivery-users')
DELIVERIES_TABLE = os.environ.get('DELIVERIES_TABLE_NAME', 'agri-delivery-deliveries')

# Client DynamoDB
dynamodb = boto3.resource('dynamodb')
users_table = dynamodb.Table(USERS_TABLE)
deliveries_table = dynamodb.Table(DELIVERIES_TABLE)


class DecimalEncoder(json.JSONEncoder):
    """Helper pour encoder les Decimal de DynamoDB en JSON"""
    def default(self, obj):
        if isinstance(obj, Decimal):
            return float(obj)
        return super().default(obj)


def convert_decimal_to_float(obj):
    """Convertir récursivement les Decimal en float"""
    if isinstance(obj, dict):
        return {k: convert_decimal_to_float(v) for k, v in obj.items()}
    elif isinstance(obj, list):
        return [convert_decimal_to_float(item) for item in obj]
    elif isinstance(obj, Decimal):
        return float(obj)
    return obj


# ========== USER OPERATIONS ==========

def get_user_by_id(user_id: str) -> Optional[User]:
    """Récupérer un utilisateur par ID"""
    try:
        response = users_table.get_item(Key={'id': user_id})
        if 'Item' in response:
            item = convert_decimal_to_float(response['Item'])
            return User(**item)
        return None
    except ClientError as e:
        print(f"Error getting user: {e}")
        return None


def get_user_by_email(email: str) -> Optional[User]:
    """Récupérer un utilisateur par email (scan sur index email)"""
    try:
        response = users_table.scan(
            FilterExpression='email = :email',
            ExpressionAttributeValues={':email': email}
        )
        if response['Items']:
            item = convert_decimal_to_float(response['Items'][0])
            return User(**item)
        return None
    except ClientError as e:
        print(f"Error getting user by email: {e}")
        return None


def create_user(user: User) -> bool:
    """Créer un nouvel utilisateur"""
    try:
        from datetime import datetime
        user_dict = user.to_dict()
        user_dict['created_at'] = datetime.utcnow().isoformat()
        users_table.put_item(Item=user_dict)
        return True
    except ClientError as e:
        print(f"Error creating user: {e}")
        return False


# ========== DELIVERY OPERATIONS ==========

def get_delivery_by_id(delivery_id: str) -> Optional[Delivery]:
    """Récupérer une livraison par ID"""
    try:
        response = deliveries_table.get_item(Key={'id': delivery_id})
        if 'Item' in response:
            item = convert_decimal_to_float(response['Item'])
            return Delivery(**item)
        return None
    except ClientError as e:
        print(f"Error getting delivery: {e}")
        return None


def get_deliveries_by_client(client_id: str) -> List[Delivery]:
    """Récupérer toutes les livraisons d'un client"""
    try:
        response = deliveries_table.query(
            IndexName='ClientIdIndex',
            KeyConditionExpression='client_id = :client_id',
            ExpressionAttributeValues={':client_id': client_id}
        )
        deliveries = []
        for item in response.get('Items', []):
            item = convert_decimal_to_float(item)
            deliveries.append(Delivery(**item))
        return deliveries
    except ClientError as e:
        print(f"Error getting client deliveries: {e}")
        return []


def get_deliveries_by_driver(driver_id: str) -> List[Delivery]:
    """Récupérer toutes les livraisons d'un livreur"""
    try:
        response = deliveries_table.query(
            IndexName='DriverIdIndex',
            KeyConditionExpression='driver_id = :driver_id',
            ExpressionAttributeValues={':driver_id': driver_id}
        )
        deliveries = []
        for item in response.get('Items', []):
            item = convert_decimal_to_float(item)
            deliveries.append(Delivery(**item))
        return deliveries
    except ClientError as e:
        print(f"Error getting driver deliveries: {e}")
        return []


def get_pending_deliveries() -> List[Delivery]:
    """Récupérer les livraisons en attente (non assignées)"""
    try:
        response = deliveries_table.scan(
            FilterExpression='attribute_not_exists(driver_id) AND #status = :status',
            ExpressionAttributeNames={'#status': 'status'},
            ExpressionAttributeValues={':status': DeliveryStatus.PENDING.value}
        )
        deliveries = []
        for item in response.get('Items', []):
            item = convert_decimal_to_float(item)
            deliveries.append(Delivery(**item))
        return deliveries
    except ClientError as e:
        print(f"Error getting pending deliveries: {e}")
        return []


def create_delivery(delivery: Delivery) -> bool:
    """Créer une nouvelle livraison"""
    try:
        from datetime import datetime
        delivery_dict = delivery.to_dict()
        delivery_dict['created_at'] = datetime.utcnow().isoformat()
        delivery_dict['updated_at'] = datetime.utcnow().isoformat()
        deliveries_table.put_item(Item=delivery_dict)
        return True
    except ClientError as e:
        print(f"Error creating delivery: {e}")
        return False


def update_delivery(delivery_id: str, updates: Dict[str, Any]) -> bool:
    """Mettre à jour une livraison"""
    try:
        from datetime import datetime
        updates['updated_at'] = datetime.utcnow().isoformat()
        
        update_expression_parts = []
        expression_attribute_values = {}
        expression_attribute_names = {}
        
        for key, value in updates.items():
            if key == 'id':
                continue
            update_expression_parts.append(f"#{key} = :{key}")
            expression_attribute_names[f"#{key}"] = key
            expression_attribute_values[f":{key}"] = value
        
        update_expression = f"SET {', '.join(update_expression_parts)}"
        
        deliveries_table.update_item(
            Key={'id': delivery_id},
            UpdateExpression=update_expression,
            ExpressionAttributeNames=expression_attribute_names,
            ExpressionAttributeValues=expression_attribute_values
        )
        return True
    except ClientError as e:
        print(f"Error updating delivery: {e}")
        return False

