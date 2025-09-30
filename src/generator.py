"""
Code Generator - Pipeline ARC complet
Compilation (C) part of the ARC pipeline
Orchestre l'analyse, la représentation et la compilation
"""

import os
from pathlib import Path
from typing import Dict, Any, List
from jinja2 import Environment, FileSystemLoader

from .transformer import parse_dsl_to_ast


class DSLCodeGenerator:
    """
    Générateur de code principal qui implémente le pipeline ARC :
    - Analyse : parse le DSL avec Lark
    - Représentation : transforme en AST Python 
    - Compilation : génère du code via templates Jinja
    """
    
    def __init__(self, templates_dir: str = None):
        """
        Initialise le générateur
        
        Args:
            templates_dir: Dossier contenant les templates Jinja
        """
        if templates_dir is None:
            # Par défaut, utilise le dossier templates relatif à ce fichier
            current_dir = Path(__file__).parent.parent
            templates_dir = current_dir / "templates"
        
        self.templates_dir = Path(templates_dir)
        self.jinja_env = Environment(
            loader=FileSystemLoader(str(self.templates_dir)),
            trim_blocks=True,
            lstrip_blocks=True
        )
    
    def generate_from_dsl(
        self, 
        dsl_code: str, 
        template_name: str,
        output_dir: str = None
    ) -> Dict[str, str]:
        """
        Génère du code à partir du DSL
        
        Args:
            dsl_code: Code DSL à analyser
            template_name: Nom du template Jinja à utiliser
            output_dir: Dossier de sortie (optionnel)
            
        Returns:
            Dict avec nom_fichier -> contenu_généré
        """
        # 🔹 ANALYSE (A) : Parse DSL → AST
        ast = parse_dsl_to_ast(dsl_code)
        
        # 🔹 COMPILATION (C) : AST → Code via Jinja
        template = self.jinja_env.get_template(template_name)
        
        generated_files = {}
        
        # Génère un fichier par modèle
        for model in ast["models"]:
            # Génère le contenu du fichier
            file_content = template.render(model=model)
            
            # Nom du fichier basé sur le nom du modèle
            file_extension = self._get_extension_from_template(template_name)
            file_name = f"{model['name'].lower()}.{file_extension}"
            
            generated_files[file_name] = file_content
            
            # Sauvegarde si un dossier de sortie est spécifié
            if output_dir:
                output_path = Path(output_dir)
                output_path.mkdir(parents=True, exist_ok=True)
                
                file_path = output_path / file_name
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(file_content)
                    
                print(f"✅ Fichier généré : {file_path}")
        
        return generated_files
    
    def _get_extension_from_template(self, template_name: str) -> str:
        """
        Extrait l'extension de fichier du nom de template
        Ex: "typescript-interface.ts.jinja" → "ts"
        """
        parts = template_name.split('.')
        if len(parts) >= 2 and parts[-1] == 'jinja':
            return parts[-2]
        return 'txt'
    
    def list_templates(self) -> List[str]:
        """Liste tous les templates disponibles"""
        templates = []
        for file_path in self.templates_dir.glob("*.jinja"):
            templates.append(file_path.name)
        return templates
    
    def generate_multiple_outputs(
        self,
        dsl_code: str,
        templates: List[str],
        output_dir: str = None
    ) -> Dict[str, Dict[str, str]]:
        """
        Génère plusieurs sorties avec différents templates
        
        Args:
            dsl_code: Code DSL
            templates: Liste des noms de templates
            output_dir: Dossier de sortie
            
        Returns:
            Dict avec template_name -> {file_name -> content}
        """
        results = {}
        
        for template_name in templates:
            print(f"🔄 Génération avec template : {template_name}")
            results[template_name] = self.generate_from_dsl(
                dsl_code, 
                template_name, 
                output_dir
            )
        
        return results


def main_example():
    """Exemple d'utilisation du générateur"""
    
    # Code DSL d'exemple 
    dsl_example = """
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
    """
    
    # Initialise le générateur
    generator = DSLCodeGenerator()
    
    print("📋 Templates disponibles :")
    for template in generator.list_templates():
        print(f"  - {template}")
    
    # Génère des interfaces TypeScript
    print("\n🔄 Génération d'interfaces TypeScript...")
    results = generator.generate_from_dsl(
        dsl_example,
        "typescript-interface.ts.jinja",
        "../output"
    )
    
    # Affiche les résultats
    print("\n📄 Fichiers générés :")
    for file_name, content in results.items():
        print(f"\n--- {file_name} ---")
        print(content)


if __name__ == "__main__":
    main_example()
