"""
Modèles de données pour Agri-Delivery
"""
from dataclasses import dataclass, asdict
from typing import Optional, List
from datetime import datetime
from enum import Enum


class UserRole(str, Enum):
    CLIENT = "Client"
    DRIVER = "Driver"


class DeliveryStatus(str, Enum):
    PENDING = "Pending"
    IN_TRANSIT = "InTransit"
    ARRIVED = "Arrived"
    DELIVERED = "Delivered"


@dataclass
class User:
    id: str
    name: str
    email: str
    role: str  # "Client" or "Driver"
    password_hash: str
    phone: Optional[str] = None
    created_at: Optional[str] = None
    
    def to_dict(self):
        """Convertir en dictionnaire pour DynamoDB"""
        data = asdict(self)
        # Ne pas exposer le hash de mot de passe dans les réponses
        data.pop('password_hash', None)
        return data


@dataclass
class Delivery:
    id: str
    client_id: str
    driver_id: Optional[str]
    pickup_address: str
    delivery_address: str
    status: str  # "Pending", "InTransit", "Arrived", "Delivered"
    current_location: Optional[str] = None  # "lat,long"
    order_details: str
    client_name: str
    client_phone: str
    driver_phone: Optional[str] = None
    proof_image_url: Optional[str] = None
    rating: Optional[int] = None
    rating_comment: Optional[str] = None
    created_at: Optional[str] = None
    updated_at: Optional[str] = None
    
    def to_dict(self):
        """Convertir en dictionnaire pour DynamoDB"""
        return asdict(self)
    
    @property
    def addresses(self) -> str:
        """Propriété calculée pour compatibilité avec le frontend"""
        return self.delivery_address or self.pickup_address or "Address not available"


@dataclass
class LoginRequest:
    email: str
    password: str


@dataclass
class RegisterRequest:
    name: str
    email: str
    password: str
    role: str
    phone: Optional[str] = None


@dataclass
class DeliveryStartRequest:
    delivery_id: str
    driver_id: str


@dataclass
class DeliveryUpdateRequest:
    delivery_id: str
    status: str
    current_location: Optional[str] = None


@dataclass
class DeliveryConfirmRequest:
    delivery_id: str
    proof_image_url: str


@dataclass
class DeliveryRateRequest:
    delivery_id: str
    rating: int
    comment: Optional[str] = None

