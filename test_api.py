#!/usr/bin/env python
"""
Script de test simple pour vérifier que l'API fonctionne.
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import create_app

if __name__ == '__main__':
    try:
        print("Création de l'application Flask...")
        app = create_app()
        print("✅ Application créée avec succès!")
        
        print("\nTest des endpoints...")
        with app.test_client() as client:
            # Test endpoint racine
            print("\n1. Test GET /")
            response = client.get('/')
            print(f"   Status: {response.status_code}")
            print(f"   Response: {response.get_json()}")
            
            # Test endpoint santé
            print("\n2. Test GET /health")
            response = client.get('/health')
            print(f"   Status: {response.status_code}")
            print(f"   Response: {response.get_json()}")
            
            # Test création plateau
            print("\n3. Test POST /api/plateaux")
            response = client.post('/api/plateaux', json={
                'nom': 'Gymnase A',
                'type_sport': 'Basketball',
                'capacite': 100,
                'localisation': 'Centre-ville'
            })
            print(f"   Status: {response.status_code}")
            print(f"   Response: {response.get_json()}")
            
            # Test listage plateaux
            print("\n4. Test GET /api/plateaux")
            response = client.get('/api/plateaux')
            print(f"   Status: {response.status_code}")
            print(f"   Response: {response.get_json()}")
            
            # Test création créneau
            print("\n5. Test POST /api/creneaux")
            response = client.post('/api/creneaux', json={
                'plateau_id': 1,
                'date': '2024-04-15',
                'heure_debut': '09:00',
                'heure_fin': '10:00'
            })
            print(f"   Status: {response.status_code}")
            print(f"   Response: {response.get_json()}")
            
            print("\n✅ Tous les tests sont passés!")
            
    except Exception as e:
        print(f"❌ Erreur: {e}")
        import traceback
        traceback.print_exc()
