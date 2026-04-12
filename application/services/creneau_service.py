"""
Service pour la gestion des créneaux (logique métier).
Pattern: Singleton - Une seule instance du service
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from infrastructure.repositories.creneau_repository import CreneauRepository
from application.services.plateau_service import PlateauService

class CreneauService:
    """
    Service de gestion des créneaux.
    Implémente le pattern Singleton pour garantir une seule instance.
    Encapsule la logique métier liée aux créneaux.
    """
    
    _instance = None
    
    def __new__(cls):
        """
        Pattern Singleton: garantit une seule instance du service.
        
        Returns:
            CreneauService: L'instance unique du service
        """
        if cls._instance is None:
            cls._instance = super(CreneauService, cls).__new__(cls)
            cls._instance.repository = CreneauRepository()
            cls._instance.plateau_service = PlateauService()
        return cls._instance
    
    def creer_creneau(self, plateau_id, date, heure_debut, heure_fin):
        """
        Crée un nouveau créneau avec validation.
        
        Args:
            plateau_id: ID du plateau
            date: Date du créneau
            heure_debut: Heure de début
            heure_fin: Heure de fin
            
        Returns:
            Creneau: Le créneau créé
            
        Raises:
            ValueError: Si les données sont invalides ou le plateau n'existe pas
        """
        # Vérifier que le plateau existe
        self.plateau_service.obtenir_plateau(plateau_id)
        
        return self.repository.creer(plateau_id, date, heure_debut, heure_fin)
    
    def obtenir_creneau(self, id):
        """
        Récupère un créneau par ID.
        
        Args:
            id: ID du créneau
            
        Returns:
            Creneau: Le créneau trouvé
            
        Raises:
            ValueError: Si le créneau n'existe pas
        """
        creneau = self.repository.obtenir(id)
        if not creneau:
            raise ValueError(f"Créneau {id} non trouvé")
        return creneau
    
    def lister_creneaux_plateau(self, plateau_id):
        """
        Liste les créneaux d'un plateau.
        
        Args:
            plateau_id: ID du plateau
            
        Returns:
            list: Liste des créneaux du plateau
            
        Raises:
            ValueError: Si le plateau n'existe pas
        """
        self.plateau_service.obtenir_plateau(plateau_id)
        return self.repository.obtenir_par_plateau(plateau_id)
    
    def lister_creneaux_disponibles(self, plateau_id):
        """
        Liste les créneaux disponibles d'un plateau.
        
        Args:
            plateau_id: ID du plateau
            
        Returns:
            list: Liste des créneaux disponibles
            
        Raises:
            ValueError: Si le plateau n'existe pas
        """
        self.plateau_service.obtenir_plateau(plateau_id)
        return self.repository.obtenir_disponibles(plateau_id)
    
    def lister_tous_creneaux(self):
        """
        Liste tous les créneaux.
        
        Returns:
            list: Liste de tous les créneaux
        """
        return self.repository.obtenir_tous()
    
    def reserver_creneau(self, creneau_id):
        """
        Marque un créneau comme réservé.
        
        Args:
            creneau_id: ID du créneau
            
        Returns:
            Creneau: Le créneau réservé
            
        Raises:
            ValueError: Si le créneau n'existe pas
        """
        creneau = self.repository.obtenir(creneau_id)
        if not creneau:
            raise ValueError(f"Créneau {creneau_id} non trouvé")
        creneau.reserver()
        return self.repository.mettre_a_jour(creneau_id, disponible=False)
    
    def liberer_creneau(self, creneau_id):
        """
        Marque un créneau comme disponible.
        
        Args:
            creneau_id: ID du créneau
            
        Returns:
            Creneau: Le créneau libéré
            
        Raises:
            ValueError: Si le créneau n'existe pas
        """
        creneau = self.repository.obtenir(creneau_id)
        if not creneau:
            raise ValueError(f"Créneau {creneau_id} non trouvé")
        creneau.liberer()
        return self.repository.mettre_a_jour(creneau_id, disponible=True)
    
    def supprimer_creneau(self, id):
        """
        Supprime un créneau.
        
        Args:
            id: ID du créneau
            
        Returns:
            Creneau: Le créneau supprimé
            
        Raises:
            ValueError: Si le créneau n'existe pas
        """
        creneau = self.repository.obtenir(id)
        if not creneau:
            raise ValueError(f"Créneau {id} non trouvé")
        return self.repository.supprimer(id)
    
    def compter_creneaux_disponibles(self, plateau_id):
        """
        Compte les créneaux disponibles d'un plateau.
        
        Args:
            plateau_id: ID du plateau
            
        Returns:
            int: Nombre de créneaux disponibles
        """
        return len(self.lister_creneaux_disponibles(plateau_id))
