"""
Service pour la gestion des plateaux (logique métier).
Pattern: Singleton - Une seule instance du service
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from infrastructure.repositories.plateau_repository import PlateauRepository

class PlateauService:
    """
    Service de gestion des plateaux.
    Implémente le pattern Singleton pour garantir une seule instance.
    Encapsule la logique métier liée aux plateaux.
    """
    
    _instance = None
    
    def __new__(cls):
        """
        Pattern Singleton: garantit une seule instance du service.
        
        Returns:
            PlateauService: L'instance unique du service
        """
        if cls._instance is None:
            cls._instance = super(PlateauService, cls).__new__(cls)
            cls._instance.repository = PlateauRepository()
        return cls._instance
    
    def creer_plateau(self, nom, type_sport, capacite, localisation):
        """
        Crée un nouveau plateau avec validation.
        
        Args:
            nom: Nom du plateau
            type_sport: Type de sport
            capacite: Capacité du plateau
            localisation: Localisation du plateau
            
        Returns:
            Plateau: Le plateau créé
            
        Raises:
            ValueError: Si les données sont invalides
        """
        return self.repository.creer(nom, type_sport, capacite, localisation)
    
    def obtenir_plateau(self, id):
        """
        Récupère un plateau par ID.
        
        Args:
            id: ID du plateau
            
        Returns:
            Plateau: Le plateau trouvé
            
        Raises:
            ValueError: Si le plateau n'existe pas
        """
        plateau = self.repository.obtenir(id)
        if not plateau:
            raise ValueError(f"Plateau {id} non trouvé")
        return plateau
    
    def lister_plateaux(self):
        """
        Liste tous les plateaux.
        
        Returns:
            list: Liste de tous les plateaux
        """
        return self.repository.obtenir_tous()
    
    def lister_par_type(self, type_sport):
        """
        Liste les plateaux par type de sport.
        
        Args:
            type_sport: Type de sport à filtrer
            
        Returns:
            list: Liste des plateaux du type spécifié
        """
        return [p for p in self.repository.obtenir_tous() if p.type_sport == type_sport]
    
    def mettre_a_jour_plateau(self, id, **kwargs):
        """
        Met à jour un plateau.
        
        Args:
            id: ID du plateau
            **kwargs: Attributs à mettre à jour
            
        Returns:
            Plateau: Le plateau mis à jour
            
        Raises:
            ValueError: Si le plateau n'existe pas
        """
        plateau = self.repository.obtenir(id)
        if not plateau:
            raise ValueError(f"Plateau {id} non trouvé")
        return self.repository.mettre_a_jour(id, **kwargs)
    
    def supprimer_plateau(self, id):
        """
        Supprime un plateau.
        
        Args:
            id: ID du plateau
            
        Returns:
            Plateau: Le plateau supprimé
            
        Raises:
            ValueError: Si le plateau n'existe pas
        """
        plateau = self.repository.obtenir(id)
        if not plateau:
            raise ValueError(f"Plateau {id} non trouvé")
        return self.repository.supprimer(id)
    
    def compter_plateaux(self):
        """
        Compte le nombre total de plateaux.
        
        Returns:
            int: Nombre de plateaux
        """
        return len(self.repository.obtenir_tous())
