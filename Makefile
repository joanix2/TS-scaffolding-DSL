# Makefile pour le projet DSL Generator
# Facilite l'exécution des tests et la gestion du projet

.PHONY: help test demo clean install tree structure

# Affichage de l'aide par défaut
help:
	@echo "🚀 DSL Generator - Commandes disponibles:"
	@echo ""
	@echo "  make install     - Installer les dépendances"
	@echo "  make test        - Exécuter le test de base"
	@echo "  make demo        - Exécuter la démo avancée"
	@echo "  make demo-full   - Exécuter la démo complète"
	@echo ""
	@echo "  📋 CLI Commands:"
	@echo "  make cli-help    - Aide de la CLI"
	@echo "  make cli-info    - Informations ARC"
	@echo "  make cli-validate - Valider un DSL"
	@echo "  make cli-generate - Générer avec CLI"
	@echo ""
	@echo "  make clean       - Nettoyer les fichiers générés"
	@echo "  make tree        - Afficher la structure du projet"
	@echo "  make structure   - Afficher la structure détaillée"
	@echo ""

# Installation des dépendances
install:
	@echo "📦 Installation des dépendances..."
	pip install -r requirements.txt

# Test de base
test:
	@echo "🧪 Exécution du test de base..."
	cd tests && python test_dsl.py

# Démo avancée
demo:
	@echo "🎯 Exécution de la démo avancée..."
	cd tests && python demo_advanced.py

# Démo complète
demo-full:
	@echo "🔥 Exécution de la démo complète..."
	cd tests && python demo_complete.py

# Nettoyage des fichiers générés
clean:
	@echo "🧹 Nettoyage des fichiers générés..."
	rm -rf output/
	rm -rf output_complete/
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	find . -name "*.pyc" -delete 2>/dev/null || true
	@echo "✅ Nettoyage terminé"

# Structure du projet
tree:
	@echo "📁 Structure du projet:"
	tree -I "__pycache__|output*" -a

# Structure détaillée avec statistiques
structure:
	@echo "📊 Structure détaillée du projet:"
	@echo ""
	tree -I "__pycache__|output*|cli_*" -a
	@echo ""
	@echo "📈 Statistiques:"
	@echo "   Python files: $$(find . -name '*.py' | wc -l)"
	@echo "   Templates: $$(find templates/ -name '*.jinja' | wc -l)"
	@echo "   Examples: $$(find examples/ -name '*.dsl' | wc -l)"

# Commandes CLI
cli-help:
	@echo "📋 Aide de la CLI:"
	python main.py --help

cli-info:
	@echo "ℹ️ Informations du pipeline ARC:"
	python main.py info

cli-validate:
	@echo "✅ Validation du DSL d'exemple:"
	python main.py validate examples/models.dsl

cli-generate:
	@echo "🔥 Génération d'exemple avec CLI:"
	python main.py generate examples/models.dsl typescript-interface.ts.jinja -o cli_example --verbose
