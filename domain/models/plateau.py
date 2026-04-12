"""
Modèle de domaine pour les plateaux sportifs.
"""
from datetime import datetime

class Plateau:
    """
    Représente un plateau sportif.
    
    Attributs:
        id: Identifiant unique du plateau
        nom: Nom du plateau
        type_sport: Type de sport (Basketball, Football, Tennis, etc.)
        capacite: Nombre de personnes maximum
        localisation: Adresse du plateau
        date_creation: Date de création
    """
    
    def __init__(self, id, nom, type_sport, capacite, localisation):
        self.id = id
        self.nom = nom
        self.type_sport = type_sport
        self.capacite = capacite
        self.localisation = localisation
        self.date_creation = datetime.now()
    
    def __repr__(self):
        return f"Plateau(id={self.id}, nom='{self.nom}', type='{self.type_sport}', capacite={self.capacite})"
    
    def __eq__(self, other):
        if not isinstance(other, Plateau):
            return False
        return self.id == other.id
    
    def valider(self):
        """Valide les données du plateau."""
        if not self.nom or len(self.nom.strip()) == 0:
            raise ValueError("Le nom du plateau est obligatoire")
        if not self.type_sport or len(self.type_sport.strip()) == 0:
            raise ValueError("Le type de sport est obligatoire")
        if self.capacite <= 0:
            raise ValueError("La capacité doit être positive")
        if not self.localisation or len(self.localisation.strip()) == 0:
            raise ValueError("La localisation est obligatoire")
        return True
