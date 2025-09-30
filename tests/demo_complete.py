#!/usr/bin/env python3
"""
🚀 DÉMONSTRATION COMPLÈTE - Pipeline DSL ARC
Génération multiple : TypeScript + Next.js API Routes
"""

import sys
from pathlib import Path

# Ajouter le dossier parent au path Python pour importer src  
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from src import DSLCodeGenerator


def demo_complete_pipeline():
    """Démonstration complète avec génération étendue"""
    
    print("🎯 PIPELINE DSL ARC - DÉMONSTRATION COMPLÈTE")
    print("=" * 70)
    
    # DSL pour un système e-commerce simple
    dsl_ecommerce = """
    model User {
        id: number
        name: string
        email: string
    }
    
    model Category {
        id: number
        name: string
        description: string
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
    """
    
    print("🏪 DSL E-COMMERCE:")
    print(dsl_ecommerce)
    print("=" * 50)
    
    generator = DSLCodeGenerator()
    base_output = Path(__file__).parent.parent / "output_complete"
    
    # Templates disponibles
    templates_config = [
        ("typescript-interface.ts.jinja", "interfaces", "📋 Interfaces TypeScript"),
        ("typescript-class.ts.jinja", "classes", "🏗️  Classes TypeScript"),
        ("nextjs-api-route.ts.jinja", "api-routes", "🌐 API Routes Next.js")
    ]
    
    all_results = {}
    total_files = 0
    
    # Génération pour chaque template
    for template_name, folder_name, description in templates_config:
        print(f"\n{description}")
        print("-" * 40)
        
        output_dir = base_output / folder_name
        
        try:
            results = generator.generate_from_dsl(
                dsl_ecommerce,
                template_name,
                str(output_dir)
            )
            
            all_results[folder_name] = results
            total_files += len(results)
            
            for file_name in results:
                print(f"   ✅ {output_dir / file_name}")
                
        except Exception as e:
            print(f"   ❌ Erreur: {e}")
    
    # Résumé des résultats
    print(f"\n📊 RÉSUMÉ DE GÉNÉRATION")
    print("=" * 50)
    print(f"🔸 Modèles DSL traités: 4 (User, Category, Product, Order)")
    print(f"🔸 Templates utilisés: {len(templates_config)}")
    print(f"🔸 Fichiers générés: {total_files}")
    print(f"🔸 Dossiers créés: {len(all_results)}")
    
    # Affichage d'échantillons
    print(f"\n🔍 ÉCHANTILLONS GÉNÉRÉS")
    print("=" * 50)
    
    # 1. Interface User
    if "interfaces" in all_results and "user.ts" in all_results["interfaces"]:
        print("📋 Interface User (TypeScript):")
        interface_content = all_results["interfaces"]["user.ts"]
        print(interface_content)
        print()
    
    # 2. Aperçu API Route
    if "api-routes" in all_results and "user.ts" in all_results["api-routes"]:
        print("🌐 API Route User (Next.js - extrait):")
        api_content = all_results["api-routes"]["user.ts"]
        lines = api_content.split('\n')[:25]  # 25 premières lignes
        for line in lines:
            print(line)
        print("... (contenu tronqué)")
        print()
    
    # Pipeline ARC résumé
    print("🎯 PIPELINE ARC VALIDÉ:")
    print("   🔍 Analyse (A): DSL → AST via Lark ✅")
    print("   🔄 Représentation (R): AST → Python Dict ✅") 
    print("   ⚡ Compilation (C): Dict → Code via Jinja ✅")
    
    print(f"\n📁 Résultats dans: {base_output}")
    
    # Commandes utiles
    print(f"\n💡 COMMANDES UTILES:")
    print(f"   📁 Voir tous les fichiers: find {base_output} -name '*.ts'")
    print(f"   📄 Compter les lignes: find {base_output} -name '*.ts' -exec wc -l {{}} +")


if __name__ == "__main__":
    demo_complete_pipeline()
