"""
Lambda function pour uploader une image de preuve vers S3
"""
import json
import sys
import os
import uuid
import base64
import boto3
from datetime import datetime

# Ajouter le chemin shared au PYTHONPATH
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'shared'))

from shared.utils import success_response, error_response, get_user_from_event, parse_event_body

# S3 Bucket
S3_BUCKET = os.environ.get('PROOF_IMAGES_BUCKET', 'agri-delivery-proof-images')
s3_client = boto3.client('s3')


def lambda_handler(event, context):
    """
    Handler Lambda pour uploader une image de preuve
    
    Event body:
    {
        "image_base64": "base64_encoded_image",
        "delivery_id": "123",
        "content_type": "image/jpeg"
    }
    
    Headers:
    Authorization: Bearer <jwt_token>
    
    Response:
    {
        "success": true,
        "data": {
            "image_url": "https://s3.amazonaws.com/bucket/path/to/image.jpg"
        }
    }
    """
    try:
        # Récupérer l'utilisateur depuis le token
        user_info = get_user_from_event(event)
        if not user_info:
            return error_response("Unauthorized", 401)
        
        user_role = user_info.get('role')
        
        # Vérifier que c'est un livreur
        if user_role != 'Driver':
            return error_response("Only drivers can upload proof images", 403)
        
        # Parser le body
        body = parse_event_body(event)
        
        if 'image_base64' not in body or 'delivery_id' not in body:
            return error_response("image_base64 and delivery_id are required", 400)
        
        image_base64 = body['image_base64']
        delivery_id = body['delivery_id']
        content_type = body.get('content_type', 'image/jpeg')
        
        # Décoder l'image
        try:
            image_data = base64.b64decode(image_base64)
        except Exception as e:
            return error_response(f"Invalid base64 image: {str(e)}", 400)
        
        # Générer un nom de fichier unique
        timestamp = datetime.utcnow().strftime('%Y%m%d_%H%M%S')
        file_key = f"proofs/{delivery_id}/{timestamp}_{uuid.uuid4().hex[:8]}.jpg"
        
        # Upload vers S3
        try:
            s3_client.put_object(
                Bucket=S3_BUCKET,
                Key=file_key,
                Body=image_data,
                ContentType=content_type,
                ACL='public-read'  # Pour permettre l'accès public (ou utiliser CloudFront)
            )
        except Exception as e:
            print(f"Error uploading to S3: {e}")
            return error_response(f"Failed to upload image: {str(e)}", 500)
        
        # Générer l'URL publique
        image_url = f"https://{S3_BUCKET}.s3.amazonaws.com/{file_key}"
        
        return success_response({
            'image_url': image_url
        }, "Image uploaded successfully")
        
    except Exception as e:
        print(f"Error uploading image: {str(e)}")
        return error_response(f"Internal server error: {str(e)}", 500)

