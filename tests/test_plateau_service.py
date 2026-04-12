"""
Tests unitaires pour PlateauService.
Couverture: Logique métier de gestion des plateaux
"""
import pytest
from application.services.plateau_service import PlateauService

@pytest.fixture
def plateau_service():
    """Fixture pour réinitialiser le service avant chaque test."""
    PlateauService._instance = None
    return PlateauService()

class TestPlateauServiceCreation:
    """Tests de création de plateaux."""
    
    def test_creer_plateau_valide(self, plateau_service):
        """Test la création d'un plateau valide."""
        plateau = plateau_service.creer_plateau("Gymnase A", "Basketball", 100, "Centre-ville")
        assert plateau.nom == "Gymnase A"
        assert plateau.type_sport == "Basketball"
        assert plateau.capacite == 100
        assert plateau.localisation == "Centre-ville"
    
    def test_creer_plateau_sans_nom(self, plateau_service):
        """Test la création d'un plateau sans nom."""
        with pytest.raises(ValueError):
            plateau_service.creer_plateau("", "Basketball", 100, "Centre-ville")
    
    def test_creer_plateau_sans_type_sport(self, plateau_service):
        """Test la création d'un plateau sans type de sport."""
        with pytest.raises(ValueError):
            plateau_service.creer_plateau("Gymnase A", "", 100, "Centre-ville")
    
    def test_creer_plateau_capacite_invalide(self, plateau_service):
        """Test la création d'un plateau avec capacité invalide."""
        with pytest.raises(ValueError):
            plateau_service.creer_plateau("Gymnase A", "Basketball", -5, "Centre-ville")
    
    def test_creer_plateau_capacite_zero(self, plateau_service):
        """Test la création d'un plateau avec capacité zéro."""
        with pytest.raises(ValueError):
            plateau_service.creer_plateau("Gymnase A", "Basketball", 0, "Centre-ville")
    
    def test_creer_plateau_sans_localisation(self, plateau_service):
        """Test la création d'un plateau sans localisation."""
        with pytest.raises(ValueError):
            plateau_service.creer_plateau("Gymnase A", "Basketball", 100, "")

class TestPlateauServiceRetrieval:
    """Tests de récupération de plateaux."""
    
    def test_obtenir_plateau_existant(self, plateau_service):
        """Test la récupération d'un plateau existant."""
        plateau = plateau_service.creer_plateau("Gymnase A", "Basketball", 100, "Centre-ville")
        retrieved = plateau_service.obtenir_plateau(plateau.id)
        assert retrieved.id == plateau.id
        assert retrieved.nom == "Gymnase A"
    
    def test_obtenir_plateau_inexistant(self, plateau_service):
        """Test la récupération d'un plateau inexistant."""
        with pytest.raises(ValueError):
            plateau_service.obtenir_plateau(999)

class TestPlateauServiceListing:
    """Tests de listage de plateaux."""
    
    def test_lister_plateaux_vide(self, plateau_service):
        """Test la liste quand aucun plateau n'existe."""
        plateaux = plateau_service.lister_plateaux()
        assert len(plateaux) == 0
    
    def test_lister_plateaux_multiple(self, plateau_service):
        """Test la liste avec plusieurs plateaux."""
        plateau_service.creer_plateau("Gymnase A", "Basketball", 100, "Centre-ville")
        plateau_service.creer_plateau("Terrain B", "Football", 200, "Banlieue")
        plateau_service.creer_plateau("Gymnase C", "Basketball", 150, "Nord")
        
        plateaux = plateau_service.lister_plateaux()
        assert len(plateaux) == 3
    
    def test_lister_par_type(self, plateau_service):
        """Test le filtrage par type de sport."""
        plateau_service.creer_plateau("Gymnase A", "Basketball", 100, "Centre-ville")
        plateau_service.creer_plateau("Terrain B", "Football", 200, "Banlieue")
        plateau_service.creer_plateau("Gymnase C", "Basketball", 150, "Nord")
        
        basketball = plateau_service.lister_par_type("Basketball")
        assert len(basketball) == 2
        assert all(p.type_sport == "Basketball" for p in basketball)
    
    def test_lister_par_type_inexistant(self, plateau_service):
        """Test le filtrage par type inexistant."""
        plateau_service.creer_plateau("Gymnase A", "Basketball", 100, "Centre-ville")
        
        tennis = plateau_service.lister_par_type("Tennis")
        assert len(tennis) == 0

class TestPlateauServiceUpdate:
    """Tests de mise à jour de plateaux."""
    
    def test_mettre_a_jour_plateau(self, plateau_service):
        """Test la mise à jour d'un plateau."""
        plateau = plateau_service.creer_plateau("Gymnase A", "Basketball", 100, "Centre-ville")
        updated = plateau_service.mettre_a_jour_plateau(plateau.id, capacite=150)
        assert updated.capacite == 150
    
    def test_mettre_a_jour_plateau_inexistant(self, plateau_service):
        """Test la mise à jour d'un plateau inexistant."""
        with pytest.raises(ValueError):
            plateau_service.mettre_a_jour_plateau(999, capacite=150)

class TestPlateauServiceDeletion:
    """Tests de suppression de plateaux."""
    
    def test_supprimer_plateau(self, plateau_service):
        """Test la suppression d'un plateau."""
        plateau = plateau_service.creer_plateau("Gymnase A", "Basketball", 100, "Centre-ville")
        plateau_service.supprimer_plateau(plateau.id)
        
        with pytest.raises(ValueError):
            plateau_service.obtenir_plateau(plateau.id)
    
    def test_supprimer_plateau_inexistant(self, plateau_service):
        """Test la suppression d'un plateau inexistant."""
        with pytest.raises(ValueError):
            plateau_service.supprimer_plateau(999)

class TestPlateauServiceSingleton:
    """Tests du pattern Singleton."""
    
    def test_singleton_instance(self):
        """Test que PlateauService est un Singleton."""
        PlateauService._instance = None
        service1 = PlateauService()
        service2 = PlateauService()
        assert service1 is service2
    
    def test_singleton_shared_data(self):
        """Test que les instances partagent les données."""
        PlateauService._instance = None
        service1 = PlateauService()
        service1.creer_plateau("Gymnase A", "Basketball", 100, "Centre-ville")
        
        service2 = PlateauService()
        plateaux = service2.lister_plateaux()
        assert len(plateaux) == 1

class TestPlateauServiceCount:
    """Tests de comptage de plateaux."""
    
    def test_compter_plateaux(self, plateau_service):
        """Test le comptage de plateaux."""
        plateau_service.creer_plateau("Gymnase A", "Basketball", 100, "Centre-ville")
        plateau_service.creer_plateau("Terrain B", "Football", 200, "Banlieue")
        
        count = plateau_service.compter_plateaux()
        assert count == 2
