"""
Routes API pour la gestion des créneaux.
Endpoints REST pour les opérations CRUD sur les créneaux.
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from flask import Blueprint, request, jsonify
from application.services.creneau_service import CreneauService

creneau_bp = Blueprint('creneaux', __name__, url_prefix='/api/creneaux')
creneau_service = CreneauService()

@creneau_bp.route('', methods=['POST'])
def creer_creneau():
    """
    Crée un nouveau créneau.
    
    Body JSON:
        {
            "plateau_id": 1,
            "date": "2024-04-15",
            "heure_debut": "09:00",
            "heure_fin": "10:00"
        }
    
    Returns:
        201: Créneau créé
        400: Données invalides
    """
    try:
        data = request.get_json()
        creneau = creneau_service.creer_creneau(
            data['plateau_id'],
            data['date'],
            data['heure_debut'],
            data['heure_fin']
        )
        return jsonify({
            'id': creneau.id,
            'plateau_id': creneau.plateau_id,
            'date': creneau.date,
            'heure_debut': creneau.heure_debut,
            'heure_fin': creneau.heure_fin,
            'disponible': creneau.disponible
        }), 201
    except ValueError as e:
        return jsonify({'erreur': str(e)}), 400
    except KeyError as e:
        return jsonify({'erreur': f'Champ manquant: {str(e)}'}), 400

@creneau_bp.route('', methods=['GET'])
def lister_creneaux():
    """
    Liste tous les créneaux.
    
    Query params:
        plateau_id: Filtrer par plateau (optionnel)
        disponibles: Si true, retourne seulement les créneaux disponibles (optionnel)
    
    Returns:
        200: Liste des créneaux
    """
    plateau_id = request.args.get('plateau_id', type=int)
    disponibles_only = request.args.get('disponibles', 'false').lower() == 'true'
    
    try:
        if plateau_id:
            if disponibles_only:
                creneaux = creneau_service.lister_creneaux_disponibles(plateau_id)
            else:
                creneaux = creneau_service.lister_creneaux_plateau(plateau_id)
        else:
            creneaux = creneau_service.lister_tous_creneaux()
        
        return jsonify([{
            'id': c.id,
            'plateau_id': c.plateau_id,
            'date': c.date,
            'heure_debut': c.heure_debut,
            'heure_fin': c.heure_fin,
            'disponible': c.disponible
        } for c in creneaux]), 200
    except ValueError as e:
        return jsonify({'erreur': str(e)}), 400

@creneau_bp.route('/<int:id>', methods=['GET'])
def obtenir_creneau(id):
    """
    Récupère un créneau par ID.
    
    Args:
        id: ID du créneau
    
    Returns:
        200: Créneau trouvé
        404: Créneau non trouvé
    """
    try:
        creneau = creneau_service.obtenir_creneau(id)
        return jsonify({
            'id': creneau.id,
            'plateau_id': creneau.plateau_id,
            'date': creneau.date,
            'heure_debut': creneau.heure_debut,
            'heure_fin': creneau.heure_fin,
            'disponible': creneau.disponible
        }), 200
    except ValueError as e:
        return jsonify({'erreur': str(e)}), 404

@creneau_bp.route('/<int:id>/reserver', methods=['POST'])
def reserver_creneau(id):
    """
    Réserve un créneau.
    
    Args:
        id: ID du créneau
    
    Returns:
        200: Créneau réservé
        404: Créneau non trouvé
    """
    try:
        creneau = creneau_service.reserver_creneau(id)
        return jsonify({
            'id': creneau.id,
            'disponible': creneau.disponible,
            'message': 'Créneau réservé avec succès'
        }), 200
    except ValueError as e:
        return jsonify({'erreur': str(e)}), 404

@creneau_bp.route('/<int:id>/liberer', methods=['POST'])
def liberer_creneau(id):
    """
    Libère un créneau.
    
    Args:
        id: ID du créneau
    
    Returns:
        200: Créneau libéré
        404: Créneau non trouvé
    """
    try:
        creneau = creneau_service.liberer_creneau(id)
        return jsonify({
            'id': creneau.id,
            'disponible': creneau.disponible,
            'message': 'Créneau libéré avec succès'
        }), 200
    except ValueError as e:
        return jsonify({'erreur': str(e)}), 404

@creneau_bp.route('/<int:id>', methods=['DELETE'])
def supprimer_creneau(id):
    """
    Supprime un créneau.
    
    Args:
        id: ID du créneau
    
    Returns:
        204: Créneau supprimé
        404: Créneau non trouvé
    """
    try:
        creneau_service.supprimer_creneau(id)
        return '', 204
    except ValueError as e:
        return jsonify({'erreur': str(e)}), 404
