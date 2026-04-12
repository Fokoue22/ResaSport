"""
Routes API pour la gestion des plateaux.
Endpoints REST pour les opérations CRUD sur les plateaux.
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from flask import Blueprint, request, jsonify
from application.services.plateau_service import PlateauService

plateau_bp = Blueprint('plateaux', __name__, url_prefix='/api/plateaux')
plateau_service = PlateauService()

@plateau_bp.route('', methods=['POST'])
def creer_plateau():
    """
    Crée un nouveau plateau.
    
    Body JSON:
        {
            "nom": "Gymnase A",
            "type_sport": "Basketball",
            "capacite": 100,
            "localisation": "Centre-ville"
        }
    
    Returns:
        201: Plateau créé
        400: Données invalides
    """
    try:
        data = request.get_json()
        plateau = plateau_service.creer_plateau(
            data['nom'],
            data['type_sport'],
            data['capacite'],
            data['localisation']
        )
        return jsonify({
            'id': plateau.id,
            'nom': plateau.nom,
            'type_sport': plateau.type_sport,
            'capacite': plateau.capacite,
            'localisation': plateau.localisation
        }), 201
    except ValueError as e:
        return jsonify({'erreur': str(e)}), 400
    except KeyError as e:
        return jsonify({'erreur': f'Champ manquant: {str(e)}'}), 400

@plateau_bp.route('', methods=['GET'])
def lister_plateaux():
    """
    Liste tous les plateaux.
    
    Query params:
        type_sport: Filtrer par type de sport (optionnel)
    
    Returns:
        200: Liste des plateaux
    """
    type_sport = request.args.get('type_sport')
    
    if type_sport:
        plateaux = plateau_service.lister_par_type(type_sport)
    else:
        plateaux = plateau_service.lister_plateaux()
    
    return jsonify([{
        'id': p.id,
        'nom': p.nom,
        'type_sport': p.type_sport,
        'capacite': p.capacite,
        'localisation': p.localisation
    } for p in plateaux]), 200

@plateau_bp.route('/<int:id>', methods=['GET'])
def obtenir_plateau(id):
    """
    Récupère un plateau par ID.
    
    Args:
        id: ID du plateau
    
    Returns:
        200: Plateau trouvé
        404: Plateau non trouvé
    """
    try:
        plateau = plateau_service.obtenir_plateau(id)
        return jsonify({
            'id': plateau.id,
            'nom': plateau.nom,
            'type_sport': plateau.type_sport,
            'capacite': plateau.capacite,
            'localisation': plateau.localisation
        }), 200
    except ValueError as e:
        return jsonify({'erreur': str(e)}), 404

@plateau_bp.route('/<int:id>', methods=['PUT'])
def mettre_a_jour_plateau(id):
    """
    Met à jour un plateau.
    
    Args:
        id: ID du plateau
    
    Body JSON:
        {
            "nom": "Gymnase A",
            "capacite": 150
        }
    
    Returns:
        200: Plateau mis à jour
        404: Plateau non trouvé
        400: Données invalides
    """
    try:
        data = request.get_json()
        plateau = plateau_service.mettre_a_jour_plateau(id, **data)
        return jsonify({
            'id': plateau.id,
            'nom': plateau.nom,
            'type_sport': plateau.type_sport,
            'capacite': plateau.capacite,
            'localisation': plateau.localisation
        }), 200
    except ValueError as e:
        return jsonify({'erreur': str(e)}), 404
    except Exception as e:
        return jsonify({'erreur': str(e)}), 400

@plateau_bp.route('/<int:id>', methods=['DELETE'])
def supprimer_plateau(id):
    """
    Supprime un plateau.
    
    Args:
        id: ID du plateau
    
    Returns:
        204: Plateau supprimé
        404: Plateau non trouvé
    """
    try:
        plateau_service.supprimer_plateau(id)
        return '', 204
    except ValueError as e:
        return jsonify({'erreur': str(e)}), 404

@plateau_bp.route('/count', methods=['GET'])
def compter_plateaux():
    """
    Compte le nombre total de plateaux.
    
    Returns:
        200: Nombre de plateaux
    """
    count = plateau_service.compter_plateaux()
    return jsonify({'count': count}), 200
