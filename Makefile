.PHONY: help install test coverage lint format clean run

help:
	@echo "ResaSport - Système de réservation de plateaux sportifs"
	@echo ""
	@echo "Commandes disponibles:"
	@echo "  make install      - Installer les dépendances"
	@echo "  make test         - Exécuter les tests"
	@echo "  make coverage     - Générer le rapport de couverture"
	@echo "  make lint         - Vérifier la qualité du code"
	@echo "  make format       - Formater le code"
	@echo "  make clean        - Nettoyer les fichiers temporaires"
	@echo "  make run          - Lancer l'application"

install:
	pip install -r requirements.txt

test:
	pytest

coverage:
	pytest --cov=application --cov=domain --cov=infrastructure --cov-report=html --cov-report=term-missing

lint:
	pylint application domain infrastructure api

format:
	black application domain infrastructure api tests

clean:
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	rm -rf .pytest_cache
	rm -rf htmlcov
	rm -rf .coverage

run:
	python -m flask run
