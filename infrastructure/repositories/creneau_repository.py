"""
Repository pour la gestion des créneaux (accès données).
Pattern: Repository - Abstraction de l'accès aux données
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from domain.models.creneau import Creneau

class CreneauRepository:
    """
    Gère l'accès aux données des créneaux.
    Implémente le pattern Repository pour abstraire l'accès aux données.
    """
    
    def __init__(self):
        """Initialise le repository avec un stockage en mémoire."""
        self.creneaux = {}
        self._id_counter = 1
    
    def creer(self, plateau_id, date, heure_debut, heure_fin):
        """
        Crée et persiste un nouveau créneau.
        
        Args:
            plateau_id: ID du plateau
            date: Date du créneau
            heure_debut: Heure de début
            heure_fin: Heure de fin
            
        Returns:
            Creneau: Le créneau créé
        """
        creneau = Creneau(self._id_counter, plateau_id, date, heure_debut, heure_fin)
        creneau.valider()
        self.creneaux[self._id_counter] = creneau
        self._id_counter += 1
        return creneau
    
    def obtenir(self, id):
        """
        Récupère un créneau par ID.
        
        Args:
            id: ID du créneau
            
        Returns:
            Creneau ou None si non trouvé
        """
        return self.creneaux.get(id)
    
    def obtenir_par_plateau(self, plateau_id):
        """
        Récupère tous les créneaux d'un plateau.
        
        Args:
            plateau_id: ID du plateau
            
        Returns:
            list: Liste des créneaux du plateau
        """
        return [c for c in self.creneaux.values() if c.plateau_id == plateau_id]
    
    def obtenir_disponibles(self, plateau_id):
        """
        Récupère les créneaux disponibles d'un plateau.
        
        Args:
            plateau_id: ID du plateau
            
        Returns:
            list: Liste des créneaux disponibles
        """
        return [c for c in self.creneaux.values() 
                if c.plateau_id == plateau_id and c.disponible]
    
    def obtenir_tous(self):
        """
        Récupère tous les créneaux.
        
        Returns:
            list: Liste de tous les créneaux
        """
        return list(self.creneaux.values())
    
    def mettre_a_jour(self, id, **kwargs):
        """
        Met à jour un créneau.
        
        Args:
            id: ID du créneau
            **kwargs: Attributs à mettre à jour
            
        Returns:
            Creneau: Le créneau mis à jour ou None
        """
        creneau = self.creneaux.get(id)
        if creneau:
            for key, value in kwargs.items():
                if hasattr(creneau, key):
                    setattr(creneau, key, value)
            creneau.valider()
        return creneau
    
    def supprimer(self, id):
        """
        Supprime un créneau.
        
        Args:
            id: ID du créneau
            
        Returns:
            Creneau: Le créneau supprimé ou None
        """
        return self.creneaux.pop(id, None)
    
    def existe(self, id):
        """
        Vérifie si un créneau existe.
        
        Args:
            id: ID du créneau
            
        Returns:
            bool: True si le créneau existe
        """
        return id in self.creneaux
