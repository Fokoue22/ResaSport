"""
Tests unitaires pour CreneauService.
Couverture: Logique métier de gestion des créneaux
"""
import pytest
from application.services.creneau_service import CreneauService
from application.services.plateau_service import PlateauService

@pytest.fixture
def setup_services():
    """Fixture pour réinitialiser les services et créer un plateau de test."""
    PlateauService._instance = None
    CreneauService._instance = None
    plateau_service = PlateauService()
    creneau_service = CreneauService()
    
    # Créer un plateau de test
    plateau = plateau_service.creer_plateau("Gymnase A", "Basketball", 100, "Centre-ville")
    
    return plateau_service, creneau_service, plateau

class TestCreneauServiceCreation:
    """Tests de création de créneaux."""
    
    def test_creer_creneau_valide(self, setup_services):
        """Test la création d'un créneau valide."""
        plateau_service, creneau_service, plateau = setup_services
        
        creneau = creneau_service.creer_creneau(plateau.id, "2024-04-15", "09:00", "10:00")
        assert creneau.plateau_id == plateau.id
        assert creneau.date == "2024-04-15"
        assert creneau.heure_debut == "09:00"
        assert creneau.heure_fin == "10:00"
        assert creneau.disponible == True
    
    def test_creer_creneau_heures_invalides(self, setup_services):
        """Test la création d'un créneau avec heures invalides."""
        plateau_service, creneau_service, plateau = setup_services
        
        with pytest.raises(ValueError):
            creneau_service.creer_creneau(plateau.id, "2024-04-15", "10:00", "09:00")
    
    def test_creer_creneau_heures_egales(self, setup_services):
        """Test la création d'un créneau avec heures égales."""
        plateau_service, creneau_service, plateau = setup_services
        
        with pytest.raises(ValueError):
            creneau_service.creer_creneau(plateau.id, "2024-04-15", "09:00", "09:00")
    
    def test_creer_creneau_plateau_inexistant(self, setup_services):
        """Test la création d'un créneau pour un plateau inexistant."""
        plateau_service, creneau_service, plateau = setup_services
        
        with pytest.raises(ValueError):
            creneau_service.creer_creneau(999, "2024-04-15", "09:00", "10:00")

class TestCreneauServiceRetrieval:
    """Tests de récupération de créneaux."""
    
    def test_obtenir_creneau_existant(self, setup_services):
        """Test la récupération d'un créneau existant."""
        plateau_service, creneau_service, plateau = setup_services
        
        creneau = creneau_service.creer_creneau(plateau.id, "2024-04-15", "09:00", "10:00")
        retrieved = creneau_service.obtenir_creneau(creneau.id)
        assert retrieved.id == creneau.id
    
    def test_obtenir_creneau_inexistant(self, setup_services):
        """Test la récupération d'un créneau inexistant."""
        plateau_service, creneau_service, plateau = setup_services
        
        with pytest.raises(ValueError):
            creneau_service.obtenir_creneau(999)

class TestCreneauServiceListing:
    """Tests de listage de créneaux."""
    
    def test_lister_creneaux_plateau(self, setup_services):
        """Test la liste des créneaux d'un plateau."""
        plateau_service, creneau_service, plateau = setup_services
        
        creneau_service.creer_creneau(plateau.id, "2024-04-15", "09:00", "10:00")
        creneau_service.creer_creneau(plateau.id, "2024-04-15", "10:00", "11:00")
        
        creneaux = creneau_service.lister_creneaux_plateau(plateau.id)
        assert len(creneaux) == 2
    
    def test_lister_creneaux_disponibles(self, setup_services):
        """Test la liste des créneaux disponibles."""
        plateau_service, creneau_service, plateau = setup_services
        
        creneau1 = creneau_service.creer_creneau(plateau.id, "2024-04-15", "09:00", "10:00")
        creneau2 = creneau_service.creer_creneau(plateau.id, "2024-04-15", "10:00", "11:00")
        
        disponibles = creneau_service.lister_creneaux_disponibles(plateau.id)
        assert len(disponibles) == 2
    
    def test_lister_tous_creneaux(self, setup_services):
        """Test la liste de tous les créneaux."""
        plateau_service, creneau_service, plateau = setup_services
        
        creneau_service.creer_creneau(plateau.id, "2024-04-15", "09:00", "10:00")
        creneau_service.creer_creneau(plateau.id, "2024-04-15", "10:00", "11:00")
        
        tous = creneau_service.lister_tous_creneaux()
        assert len(tous) == 2

class TestCreneauServiceReservation:
    """Tests de réservation de créneaux."""
    
    def test_reserver_creneau(self, setup_services):
        """Test la réservation d'un créneau."""
        plateau_service, creneau_service, plateau = setup_services
        
        creneau = creneau_service.creer_creneau(plateau.id, "2024-04-15", "09:00", "10:00")
        creneau_service.reserver_creneau(creneau.id)
        
        disponibles = creneau_service.lister_creneaux_disponibles(plateau.id)
        assert len(disponibles) == 0
    
    def test_liberer_creneau(self, setup_services):
        """Test la libération d'un créneau."""
        plateau_service, creneau_service, plateau = setup_services
        
        creneau = creneau_service.creer_creneau(plateau.id, "2024-04-15", "09:00", "10:00")
        creneau_service.reserver_creneau(creneau.id)
        creneau_service.liberer_creneau(creneau.id)
        
        disponibles = creneau_service.lister_creneaux_disponibles(plateau.id)
        assert len(disponibles) == 1
    
    def test_reserver_creneau_inexistant(self, setup_services):
        """Test la réservation d'un créneau inexistant."""
        plateau_service, creneau_service, plateau = setup_services
        
        with pytest.raises(ValueError):
            creneau_service.reserver_creneau(999)

class TestCreneauServiceDeletion:
    """Tests de suppression de créneaux."""
    
    def test_supprimer_creneau(self, setup_services):
        """Test la suppression d'un créneau."""
        plateau_service, creneau_service, plateau = setup_services
        
        creneau = creneau_service.creer_creneau(plateau.id, "2024-04-15", "09:00", "10:00")
        creneau_service.supprimer_creneau(creneau.id)
        
        with pytest.raises(ValueError):
            creneau_service.obtenir_creneau(creneau.id)

class TestCreneauServiceCount:
    """Tests de comptage de créneaux."""
    
    def test_compter_creneaux_disponibles(self, setup_services):
        """Test le comptage des créneaux disponibles."""
        plateau_service, creneau_service, plateau = setup_services
        
        creneau1 = creneau_service.creer_creneau(plateau.id, "2024-04-15", "09:00", "10:00")
        creneau2 = creneau_service.creer_creneau(plateau.id, "2024-04-15", "10:00", "11:00")
        
        count = creneau_service.compter_creneaux_disponibles(plateau.id)
        assert count == 2
        
        creneau_service.reserver_creneau(creneau1.id)
        count = creneau_service.compter_creneaux_disponibles(plateau.id)
        assert count == 1
