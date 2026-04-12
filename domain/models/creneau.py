"""
Modèle de domaine pour les créneaux horaires.
"""
from datetime import datetime

class Creneau:
    """
    Représente un créneau horaire disponible sur un plateau.
    
    Attributs:
        id: Identifiant unique du créneau
        plateau_id: ID du plateau associé
        date: Date du créneau (format: YYYY-MM-DD)
        heure_debut: Heure de début (format: HH:MM)
        heure_fin: Heure de fin (format: HH:MM)
        disponible: Booléen indiquant la disponibilité
        date_creation: Date de création
    """
    
    def __init__(self, id, plateau_id, date, heure_debut, heure_fin, disponible=True):
        self.id = id
        self.plateau_id = plateau_id
        self.date = date
        self.heure_debut = heure_debut
        self.heure_fin = heure_fin
        self.disponible = disponible
        self.date_creation = datetime.now()
    
    def __repr__(self):
        status = "Disponible" if self.disponible else "Réservé"
        return f"Creneau(id={self.id}, plateau_id={self.plateau_id}, {self.date} {self.heure_debut}-{self.heure_fin}, {status})"
    
    def __eq__(self, other):
        if not isinstance(other, Creneau):
            return False
        return self.id == other.id
    
    def valider(self):
        """Valide les données du créneau."""
        if not self.date or len(self.date.strip()) == 0:
            raise ValueError("La date est obligatoire")
        if not self.heure_debut or len(self.heure_debut.strip()) == 0:
            raise ValueError("L'heure de début est obligatoire")
        if not self.heure_fin or len(self.heure_fin.strip()) == 0:
            raise ValueError("L'heure de fin est obligatoire")
        if self.heure_debut >= self.heure_fin:
            raise ValueError("L'heure de début doit être avant l'heure de fin")
        if self.plateau_id <= 0:
            raise ValueError("L'ID du plateau doit être positif")
        return True
    
    def reserver(self):
        """Marque le créneau comme réservé."""
        self.disponible = False
    
    def liberer(self):
        """Marque le créneau comme disponible."""
        self.disponible = True
