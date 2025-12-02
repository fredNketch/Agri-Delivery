"""
Wrapper pour les fonctions d'authentification
"""
import sys
import os

# Rediriger vers login.py par défaut
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'shared'))
from login import lambda_handler

