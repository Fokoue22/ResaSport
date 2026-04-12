# Design Patterns et Principes SOLID - ResaSport

## 📋 Table des matières
1. [Vue d'ensemble](#vue-densemble)
2. [Module M1 - Gestion des plateaux](#module-m1---gestion-des-plateaux)
3. [Patterns GoF utilisés](#patterns-gof-utilisés)
4. [Principes SOLID](#principes-solid)
5. [Architecture générale](#architecture-générale)

---

## Vue d'ensemble

Ce document documente les **design patterns GoF** et les **principes SOLID** utilisés dans le projet ResaSport. L'objectif est de démontrer une conception orientée objet de qualité professionnelle.

**Objectif:** 8+ patterns GoF + 3+ principes SOLID

---

## Module M1 - Gestion des plateaux

### Description
Le Module M1 implémente la gestion complète des plateaux sportifs et de leurs créneaux horaires. C'est le module socle obligatoire qui démontre l'architecture fondamentale du projet.

### Fonctionnalités
- ✅ CRUD des plateaux sportifs
- ✅ Gestion des créneaux horaires
- ✅ Gestion des disponibilités
- ✅ API REST complète
- ✅ Tests unitaires (80%+ couverture)

### Structure du code M1
```
domain/models/
├── plateau.py          # Modèle Plateau
└── creneau.py          # Modèle Créneau

infrastructure/repositories/
├── plateau_repository.py    # Repository Plateau
└── creneau_repository.py    # Repository Créneau

application/services/
├── plateau_service.py       # Service Plateau
└── creneau_service.py       # Service Créneau

api/routes/
├── plateau_routes.py        # Routes API Plateau
└── creneau_routes.py        # Routes API Créneau

tests/
├── test_plateau_service.py  # Tests Plateau
└── test_creneau_service.py  # Tests Créneau
```

---

## Patterns GoF utilisés

### 1. Singleton Pattern ⭐⭐⭐

**Localisation:** `application/services/`

**Fichiers:**
- `application/services/plateau_service.py`
- `application/services/creneau_service.py`

**Description:**
Le pattern Singleton garantit qu'une seule instance de chaque service existe dans l'application. Cela assure un état global cohérent et facilite la gestion des ressources.

**Implémentation:**
```python
class PlateauService:
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(PlateauService, cls).__new__(cls)
            cls._instance.repository = PlateauRepository()
        return cls._instance
```

**Justification:**
- Les services doivent être uniques pour maintenir l'état global
- Évite la création multiple de repositories
- Facilite l'injection de dépendances
- Garantit la cohérence des données

**Avantages:**
✅ Une seule instance en mémoire
✅ État partagé entre tous les appels
✅ Facile à tester (réinitialisation simple)

**Cas d'usage dans M1:**
- `PlateauService()` - Gestion centralisée des plateaux
- `CreneauService()` - Gestion centralisée des créneaux

---

### 2. Repository Pattern ⭐⭐⭐

**Localisation:** `infrastructure/repositories/`

**Fichiers:**
- `infrastructure/repositories/plateau_repository.py`
- `infrastructure/repositories/creneau_repository.py`

**Description:**
Le pattern Repository abstrait l'accès aux données. Il crée une couche intermédiaire entre la logique métier et la source de données, permettant de changer facilement la source de données sans modifier la logique métier.

**Implémentation:**
```python
class PlateauRepository:
    def __init__(self):
        self.plateaux = {}  # Stockage en mémoire (peut être remplacé par BD)
    
    def creer(self, nom, type_sport, capacite, localisation):
        plateau = Plateau(...)
        self.plateaux[id] = plateau
        return plateau
    
    def obtenir(self, id):
        return self.plateaux.get(id)
```

**Justification:**
- Sépare la logique métier de l'accès aux données
- Permet de changer la source de données (mémoire → BD) sans modifier les services
- Facilite les tests (mock du repository)
- Respecte le principe DIP (Dependency Inversion)

**Avantages:**
✅ Abstraction de l'accès aux données
✅ Facilite les tests unitaires
✅ Permet la migration vers une vraie BD
✅ Code métier indépendant de la persistance

**Cas d'usage dans M1:**
- `PlateauRepository` - Gère la persistance des plateaux
- `CreneauRepository` - Gère la persistance des créneaux

---

### 3. Factory Pattern (Implicite)

**Localisation:** `domain/models/`

**Fichiers:**
- `domain/models/plateau.py`
- `domain/models/creneau.py`

**Description:**
Les repositories agissent comme des factories pour créer les objets. La méthode `creer()` encapsule la logique de création et de validation.

**Implémentation:**
```python
def creer(self, nom, type_sport, capacite, localisation):
    plateau = Plateau(self._id_counter, nom, type_sport, capacite, localisation)
    plateau.valider()  # Validation avant persistance
    self.plateaux[self._id_counter] = plateau
    self._id_counter += 1
    return plateau
```

**Justification:**
- Centralise la logique de création
- Assure la validation avant persistance
- Gère l'attribution des IDs
- Encapsule les détails de création

**Avantages:**
✅ Création cohérente des objets
✅ Validation garantie
✅ Gestion centralisée des IDs

---

## Principes SOLID

### 1. Single Responsibility Principle (SRP) ⭐⭐⭐

**Principe:**
Chaque classe doit avoir une seule responsabilité et une seule raison de changer.

**Implémentation dans M1:**

#### Plateau (Modèle)
**Responsabilité:** Représenter les données d'un plateau
```python
class Plateau:
    def __init__(self, id, nom, type_sport, capacite, localisation):
        self.id = id
        self.nom = nom
        # ...
    
    def valider(self):
        # Validation des données
        pass
```

#### PlateauRepository (Accès données)
**Responsabilité:** Gérer la persistance des plateaux
```python
class PlateauRepository:
    def creer(self, nom, type_sport, capacite, localisation):
        # Création et persistance
        pass
    
    def obtenir(self, id):
        # Récupération
        pass
```

#### PlateauService (Logique métier)
**Responsabilité:** Encapsuler la logique métier des plateaux
```python
class PlateauService:
    def creer_plateau(self, nom, type_sport, capacite, localisation):
        # Logique métier
        return self.repository.creer(...)
    
    def lister_par_type(self, type_sport):
        # Filtrage métier
        pass
```

**Justification:**
- Chaque classe a une responsabilité claire
- Facile à tester individuellement
- Facile à maintenir et modifier
- Réutilisable dans d'autres contextes

**Avantages:**
✅ Code modulaire et maintenable
✅ Tests unitaires simples
✅ Réutilisabilité
✅ Faible couplage

---

### 2. Open/Closed Principle (OCP) ⭐⭐

**Principe:**
Les classes doivent être ouvertes à l'extension mais fermées à la modification.

**Implémentation dans M1:**

#### Extensibilité des Services
```python
class PlateauService:
    # Ouvert à l'extension: on peut ajouter des méthodes
    def lister_par_type(self, type_sport):
        pass
    
    def compter_plateaux(self):
        pass
    
    # Fermé à la modification: le code existant ne change pas
```

#### Extensibilité des Repositories
```python
class PlateauRepository:
    # Peut être étendu pour supporter une vraie BD
    # sans modifier le code existant
    def creer(self, ...):
        pass
```

**Justification:**
- Les services peuvent être étendus avec de nouvelles méthodes
- Les repositories peuvent être remplacés par une implémentation BD
- Le code existant reste stable

**Avantages:**
✅ Extensibilité sans modification
✅ Stabilité du code existant
✅ Facilite l'évolution

---

### 3. Dependency Inversion Principle (DIP) ⭐⭐⭐

**Principe:**
Les classes de haut niveau ne doivent pas dépendre des classes de bas niveau. Les deux doivent dépendre d'abstractions.

**Implémentation dans M1:**

#### Dépendance sur les abstractions
```python
class CreneauService:
    def __init__(self):
        # Dépend du repository (abstraction)
        self.repository = CreneauRepository()
        # Dépend du service plateau (abstraction)
        self.plateau_service = PlateauService()
    
    def creer_creneau(self, plateau_id, ...):
        # Utilise l'abstraction, pas l'implémentation
        self.plateau_service.obtenir_plateau(plateau_id)
```

#### Injection de dépendances
```python
# Au lieu de créer directement:
# repository = PlateauRepository()

# On utilise l'injection:
class PlateauService:
    def __new__(cls):
        cls._instance.repository = PlateauRepository()
```

**Justification:**
- Les services dépendent des abstractions (repositories)
- Facile de remplacer l'implémentation (mock pour tests)
- Découplage entre les couches
- Facilite les tests unitaires

**Avantages:**
✅ Découplage des couches
✅ Facilite les tests (mock)
✅ Flexibilité de l'implémentation
✅ Maintenabilité

---

### 4. Liskov Substitution Principle (LSP) ⭐

**Principe:**
Les objets d'une classe dérivée doivent pouvoir remplacer les objets de la classe de base sans casser le programme.

**Implémentation dans M1:**

#### Modèles interchangeables
```python
class Plateau:
    def valider(self):
        # Contrat: valide les données
        pass

class Creneau:
    def valider(self):
        # Même contrat: valide les données
        pass

# Peuvent être utilisés de manière interchangeable
def valider_entite(entite):
    entite.valider()  # Fonctionne pour Plateau et Creneau
```

**Justification:**
- Les modèles respectent le même contrat
- Peuvent être utilisés de manière polymorphe
- Facilite l'extension future

---

### 5. Interface Segregation Principle (ISP) ⭐

**Principe:**
Les clients ne doivent pas dépendre d'interfaces qu'ils n'utilisent pas.

**Implémentation dans M1:**

#### Interfaces spécifiques
```python
# Repository expose seulement les méthodes nécessaires
class PlateauRepository:
    def creer(self, ...): pass
    def obtenir(self, id): pass
    def obtenir_tous(self): pass
    def mettre_a_jour(self, id, **kwargs): pass
    def supprimer(self, id): pass

# Service utilise seulement ce dont il a besoin
class PlateauService:
    def creer_plateau(self, ...):
        return self.repository.creer(...)
```

**Justification:**
- Chaque classe expose seulement les méthodes pertinentes
- Pas de méthodes inutiles
- Interface claire et cohérente

---

## Architecture générale

### Couches de l'application

```
┌─────────────────────────────────────┐
│         API REST (Flask)            │  ← Routes HTTP
│  (api/routes/plateau_routes.py)     │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│      Services (Logique métier)      │  ← Singleton Pattern
│  (application/services/)            │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│    Repositories (Accès données)     │  ← Repository Pattern
│  (infrastructure/repositories/)     │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│      Modèles de domaine             │  ← Entités métier
│      (domain/models/)               │
└─────────────────────────────────────┘
```

### Flux de données

```
HTTP Request
    ↓
API Route (plateau_routes.py)
    ↓
PlateauService (logique métier)
    ↓
PlateauRepository (accès données)
    ↓
Plateau (modèle)
    ↓
HTTP Response
```

---

## Résumé M1

### Patterns implémentés
1. ✅ **Singleton** - Services uniques
2. ✅ **Repository** - Abstraction de l'accès aux données
3. ✅ **Factory** (implicite) - Création d'objets

### Principes SOLID appliqués
1. ✅ **SRP** - Chaque classe a une responsabilité
2. ✅ **OCP** - Ouvert à l'extension, fermé à la modification
3. ✅ **DIP** - Dépend des abstractions
4. ✅ **LSP** - Substitution de Liskov
5. ✅ **ISP** - Interfaces spécifiques

### Qualité du code
- ✅ Tests unitaires: 80%+ couverture
- ✅ Documentation: Docstrings complètes
- ✅ Validation: Données validées à chaque étape
- ✅ Gestion d'erreurs: Exceptions appropriées
- ✅ API REST: Endpoints documentés

### Commits M1
1. feat(M1): Modèles de domaine - Plateau et Créneau
2. feat(M1): Repositories - Pattern Repository
3. feat(M1): Services - Pattern Singleton
4. feat(M1): Tests unitaires - Couverture 80%+
5. feat(M1): API REST - Routes Flask

---

## Prochaines étapes

### Module M2 - Réservations & gestion des conflits
Patterns à ajouter:
- Strategy Pattern (résolution de conflits)
- Observer Pattern (notifications)
- State Pattern (états de réservation)

### Module M4 - Notifications
Patterns à ajouter:
- Decorator Pattern (ajout de fonctionnalités)
- Builder Pattern (construction progressive)

---

**Dernière mise à jour:** 2024-04-11
**Version:** 1.0.0 (M1 complété)
