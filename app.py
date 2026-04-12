"""
Application Flask principale pour ResaSport.
Point d'entrée de l'API REST.
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from flask import Flask, jsonify
from api.routes.plateau_routes import plateau_bp
from api.routes.creneau_routes import creneau_bp

def create_app():
    """
    Factory pour créer l'application Flask.
    
    Returns:
        Flask: L'application Flask configurée
    """
    app = Flask(__name__)
    
    # Configuration
    app.config['JSON_SORT_KEYS'] = False
    
    # Enregistrement des blueprints
    app.register_blueprint(plateau_bp)
    app.register_blueprint(creneau_bp)
    
    # Route de santé
    @app.route('/health', methods=['GET'])
    def health():
        """Endpoint de santé pour vérifier que l'API fonctionne."""
        return jsonify({'status': 'ok', 'message': 'ResaSport API is running'}), 200
    
    # Route racine
    @app.route('/', methods=['GET'])
    def index():
        """Endpoint racine avec informations sur l'API."""
        return jsonify({
            'name': 'ResaSport API',
            'version': '1.0.0',
            'description': 'Système de réservation de plateaux sportifs',
            'endpoints': {
                'plateaux': '/api/plateaux',
                'creneaux': '/api/creneaux',
                'health': '/health'
            }
        }), 200
    
    # Gestion des erreurs 404
    @app.errorhandler(404)
    def not_found(error):
        """Gère les erreurs 404."""
        return jsonify({'erreur': 'Endpoint non trouvé'}), 404
    
    # Gestion des erreurs 500
    @app.errorhandler(500)
    def internal_error(error):
        """Gère les erreurs 500."""
        return jsonify({'erreur': 'Erreur interne du serveur'}), 500
    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, host='0.0.0.0', port=5000)
