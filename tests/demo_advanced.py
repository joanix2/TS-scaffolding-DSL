#!/usr/bin/env python3
"""
Démonstration avancée du pipeline DSL ARC
Génère plusieurs types de sorties dans des dossiers séparés
"""

import sys
import os
from pathlib import Path

# Ajouter le dossier parent au path Python pour importer src
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from src import DSLCodeGenerator


def demo_advanced_pipeline():
    """Démonstration avancée avec séparation des sorties"""
    
    print("🔥 DÉMONSTRATION AVANCÉE - Pipeline DSL ARC")
    print("=" * 60)
    
    # Code DSL étendu
    dsl_code = """
    model User {
        id: number
        name: string
        email: string
    }
    
    model Product {
        id: number
        title: string
        price: number
        inStock: boolean
    }
    
    model Order {
        id: number
        userId: number
        productId: number
        quantity: number
    }
    
    model Category {
        id: number
        name: string
        description: string
    }
    """
    
    print("📝 DSL Input:")
    print(dsl_code)
    print("-" * 40)
    
    generator = DSLCodeGenerator()
    base_output = Path(__file__).parent.parent / "output"
    
    # 1. Génération d'interfaces TypeScript
    print("\n🔸 1. Génération d'INTERFACES TypeScript")
    interface_dir = base_output / "interfaces"
    interface_results = generator.generate_from_dsl(
        dsl_code,
        "typescript-interface.ts.jinja", 
        str(interface_dir)
    )
    
    for file_name in interface_results:
        print(f"   ✅ {interface_dir / file_name}")
    
    # 2. Génération de classes TypeScript  
    print("\n🔸 2. Génération de CLASSES TypeScript")
    class_dir = base_output / "classes"
    class_results = generator.generate_from_dsl(
        dsl_code,
        "typescript-class.ts.jinja",
        str(class_dir) 
    )
    
    for file_name in class_results:
        print(f"   ✅ {class_dir / file_name}")
    
    # 3. Affichage des résultats
    print(f"\n📄 RÉSULTATS GÉNÉRÉS:")
    print(f"📁 Interfaces: {len(interface_results)} fichiers dans {interface_dir}")
    print(f"📁 Classes: {len(class_results)} fichiers dans {class_dir}")
    
    # 4. Aperçu du contenu
    print(f"\n🔍 APERÇU - Interface User:")
    print("-" * 30)
    print(interface_results["user.ts"])
    
    print(f"\n🔍 APERÇU - Classe Product (premier extrait):")
    print("-" * 30)
    product_class = class_results["product.ts"]
    lines = product_class.split('\n')
    for line in lines[:15]:  # Premiers 15 lignes
        print(line)
    print("...")
    
    # 5. Statistiques
    total_lines = sum(len(content.split('\n')) for content in interface_results.values())
    total_lines += sum(len(content.split('\n')) for content in class_results.values())
    
    print(f"\n📊 STATISTIQUES:")
    print(f"   🔸 Modèles DSL traités: 4")
    print(f"   🔸 Fichiers générés: {len(interface_results) + len(class_results)}")
    print(f"   🔸 Lignes de code total: {total_lines}")
    print(f"   🔸 Pipeline ARC: ✅ Analyse → ✅ Représentation → ✅ Compilation")


if __name__ == "__main__":
    demo_advanced_pipeline()
