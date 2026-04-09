# Design Patterns - ResaSport

## Vue d'ensemble
Ce document documente les 8+ design patterns GoF utilisés dans le projet ResaSport.

### 1. Singleton Pattern
**Localisation**: `application/services/`
**Description**: Assure une seule instance des services (PlateauService, CreneauService, ReservationService)
**Justification**: Les services doivent être uniques pour gérer l'état global de l'application

### 2. Repository Pattern
**Localisation**: `infrastructure/repositories/`
**Description**: Abstraction de l'accès aux données
**Justification**: Sépare la logique métier de l'accès aux données (SOLID - Dependency Inversion)

### 3. Factory Pattern
**Localisation**: `application/factories/`
**Description**: Création d'objets complexes (Réservations, Créneaux)
**Justification**: Centralise la logique de création

### 4. Observer Pattern
**Localisation**: `application/observers/`
**Description**: Notifications lors de changements d'état (réservation confirmée, annulée)
**Justification**: Découplage entre les services et les notifications

### 5. Strategy Pattern
**Localisation**: `application/strategies/`
**Description**: Différentes stratégies de résolution de conflits
**Justification**: Permet de changer l'algorithme de résolution à l'exécution

### 6. Decorator Pattern
**Localisation**: `application/decorators/`
**Description**: Ajout de fonctionnalités aux réservations (logging, validation)
**Justification**: Ajoute des responsabilités sans modifier les classes existantes

### 7. Builder Pattern
**Localisation**: `application/builders/`
**Description**: Construction progressive de réservations complexes
**Justification**: Simplifie la création d'objets avec plusieurs paramètres

### 8. State Pattern
**Localisation**: `domain/states/`
**Description**: Gestion des états de réservation (confirmée, en attente, annulée)
**Justification**: Encapsule les comportements liés aux états

## Principes SOLID

### Single Responsibility Principle (SRP)
- Chaque classe a une seule responsabilité
- Services: logique métier
- Repositories: accès données
- Models: représentation des données

### Open/Closed Principle (OCP)
- Ouvert à l'extension (nouvelles stratégies de résolution)
- Fermé à la modification (pas de changement des classes existantes)

### Liskov Substitution Principle (LSP)
- Les sous-classes peuvent remplacer les classes parentes
- Toutes les stratégies implémentent la même interface

### Interface Segregation Principle (ISP)
- Interfaces spécifiques pour chaque responsabilité
- Pas d'interfaces "fat"

### Dependency Inversion Principle (DIP)
- Dépend des abstractions, pas des implémentations concrètes
- Injection de dépendances dans les services
