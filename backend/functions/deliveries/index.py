"""
Wrapper pour les fonctions de livraison
"""
import sys
import os

# Rediriger vers get_client.py par défaut
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'shared'))
from get_client import lambda_handler

