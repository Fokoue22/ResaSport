# ResaSport - Système de réservation de plateaux sportifs

## Description

ResaSport est un système complet de réservation de plateaux sportifs développé en Python.

## Modules

### M1 - Gestion des plateaux (Obligatoire)
- CRUD des plateaux sportifs
- Définition des créneaux horaires
- Gestion des disponibilités

### M2 - Réservation & gestion des conflits
- Création de réservations
- Détection automatique de conflits
- Liste d'attente

### M4 - Notifications email et SMS
- Confirmations par email/SMS
- Rappels 24h avant
- Récapitulatifs hebdomadaires

## Architecture

```
ResaSport/
├── domain/                 # Modèles de domaine
├── application/            # Logique métier
├── infrastructure/         # Accès aux données
├── api/                    # API REST
├── tests/                  # Tests unitaires
└── docs/                   # Documentation
```

## Design Patterns

8+ patterns GoF implémentés:
1. Singleton
2. Repository
3. Factory
4. Observer
5. Strategy
6. Decorator
7. Builder
8. State

Voir [PATTERNS.md](PATTERNS.md) pour les détails.

## Principes SOLID

- Single Responsibility
- Open/Closed
- Liskov Substitution
- Interface Segregation
- Dependency Inversion

## Installation

```bash
git clone <url-du-repo>
cd ResaSport
python -m venv venv
source venv/bin/activate
make install
```

## Tests

```bash
make test
make coverage
```

Objectif: **80%+ de couverture**

## Dépendances

- Flask
- SQLAlchemy
- pytest
- pytest-cov
- python-dotenv
- requests

## APIs externes

1. SendGrid - Emails
2. Twilio - SMS

## Commandes

```bash
make help       # Aide
make install    # Installer
make test       # Tests
make coverage   # Couverture
make run        # Lancer
```

