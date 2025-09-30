#!/usr/bin/env python3
"""
Script de test pour valider le pipeline ARC complet
"""

import sys
import os
from pathlib import Path

# Ajouter le dossier parent au path Python pour importer src
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from src import DSLCodeGenerator


def test_dsl_pipeline():
    """Test complet du pipeline ARC"""
    
    print("🚀 Test du pipeline DSL ARC")
    print("=" * 50)
    
    # 1. Charger le fichier DSL d'exemple
    dsl_file = Path(__file__).parent.parent / "examples" / "models.dsl"
    
    with open(dsl_file, 'r', encoding='utf-8') as f:
        dsl_code = f.read()
    
    print("📄 Code DSL chargé :")
    print(dsl_code)
    print("-" * 30)
    
    # 2. Initialiser le générateur
    generator = DSLCodeGenerator()
    
    # 3. Lister les templates disponibles
    print("\n📋 Templates disponibles :")
    templates = generator.list_templates()
    for i, template in enumerate(templates, 1):
        print(f"  {i}. {template}")
    
    # 4. Générer avec différents templates
    output_dir = Path(__file__).parent.parent / "output"
    
    print(f"\n🔄 Génération dans : {output_dir}")
    
    for template in templates:
        print(f"\n--- Génération avec {template} ---")
        try:
            results = generator.generate_from_dsl(
                dsl_code, 
                template, 
                str(output_dir)
            )
            
            # Afficher un aperçu du premier fichier généré
            if results:
                first_file = list(results.keys())[0]
                content = results[first_file]
                preview = content[:300] + "..." if len(content) > 300 else content
                print(f"📄 Aperçu de {first_file}:")
                print(preview)
                
        except Exception as e:
            print(f"❌ Erreur : {e}")
    
    print("\n✅ Test terminé !")


if __name__ == "__main__":
    test_dsl_pipeline()
