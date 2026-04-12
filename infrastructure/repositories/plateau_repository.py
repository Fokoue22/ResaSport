"""
Repository pour la gestion des plateaux (accès données).
Pattern: Repository - Abstraction de l'accès aux données
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from domain.models.plateau import Plateau

class PlateauRepository:
    """
    Gère l'accès aux données des plateaux.
    Implémente le pattern Repository pour abstraire l'accès aux données.
    """
    
    def __init__(self):
        """Initialise le repository avec un stockage en mémoire."""
        self.plateaux = {}
        self._id_counter = 1
    
    def creer(self, nom, type_sport, capacite, localisation):
        """
        Crée et persiste un nouveau plateau.
        
        Args:
            nom: Nom du plateau
            type_sport: Type de sport
            capacite: Capacité du plateau
            localisation: Localisation du plateau
            
        Returns:
            Plateau: Le plateau créé
        """
        plateau = Plateau(self._id_counter, nom, type_sport, capacite, localisation)
        plateau.valider()
        self.plateaux[self._id_counter] = plateau
        self._id_counter += 1
        return plateau
    
    def obtenir(self, id):
        """
        Récupère un plateau par ID.
        
        Args:
            id: ID du plateau
            
        Returns:
            Plateau ou None si non trouvé
        """
        return self.plateaux.get(id)
    
    def obtenir_tous(self):
        """
        Récupère tous les plateaux.
        
        Returns:
            list: Liste de tous les plateaux
        """
        return list(self.plateaux.values())
    
    def mettre_a_jour(self, id, **kwargs):
        """
        Met à jour un plateau.
        
        Args:
            id: ID du plateau
            **kwargs: Attributs à mettre à jour
            
        Returns:
            Plateau: Le plateau mis à jour ou None
        """
        plateau = self.plateaux.get(id)
        if plateau:
            for key, value in kwargs.items():
                if hasattr(plateau, key):
                    setattr(plateau, key, value)
            plateau.valider()
        return plateau
    
    def supprimer(self, id):
        """
        Supprime un plateau.
        
        Args:
            id: ID du plateau
            
        Returns:
            Plateau: Le plateau supprimé ou None
        """
        return self.plateaux.pop(id, None)
    
    def existe(self, id):
        """
        Vérifie si un plateau existe.
        
        Args:
            id: ID du plateau
            
        Returns:
            bool: True si le plateau existe
        """
        return id in self.plateaux
