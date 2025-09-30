#!/usr/bin/env python3
"""
🚀 DSL Generator - CLI avec Click
Pipeline ARC : Analyse, Représentation, Compilation
"""

import click
from pathlib import Path
from src import DSLCodeGenerator


@click.group(invoke_without_command=True)
@click.option('--version', is_flag=True, help='Afficher la version')
@click.pass_context
def cli(ctx, version):
    """🚀 Générateur de code DSL avec pipeline ARC
    
    Pipeline: Analyse → Représentation → Compilation
    """
    if version:
        click.echo("DSL Generator v1.0.0 - Pipeline ARC")
        return
    
    if ctx.invoked_subcommand is None:
        click.echo(ctx.get_help())


@cli.command()
def templates():
    """📋 Lister tous les templates disponibles"""
    generator = DSLCodeGenerator()
    templates_list = generator.list_templates()
    
    click.echo("📋 Templates disponibles:")
    for i, template in enumerate(templates_list, 1):
        click.echo(f"  {i}. {template}")


@cli.command()
@click.argument('dsl_file', type=click.Path(exists=True))
@click.argument('template')
@click.option('-o', '--output', help='Dossier de sortie')
@click.option('--verbose', '-v', is_flag=True, help='Mode verbeux')
def generate(dsl_file, template, output, verbose):
    """🔥 Générer du code à partir d'un fichier DSL
    
    DSL_FILE: Chemin vers le fichier DSL
    TEMPLATE: Nom du template Jinja à utiliser
    
    Exemples:
      dslgen generate examples/models.dsl typescript-interface.ts.jinja
      dslgen generate examples/models.dsl nextjs-api-route.ts.jinja -o api/
    """
    generator = DSLCodeGenerator()
    
    # Vérifier que le template existe
    available_templates = generator.list_templates()
    if template not in available_templates:
        click.echo(f"❌ Erreur: Template '{template}' non trouvé")
        click.echo(f"📋 Templates disponibles: {', '.join(available_templates)}")
        raise click.Abort()
    
    # Charger le fichier DSL
    dsl_path = Path(dsl_file)
    try:
        with open(dsl_path, 'r', encoding='utf-8') as f:
            dsl_content = f.read()
    except Exception as e:
        click.echo(f"❌ Erreur lors de la lecture du fichier: {e}")
        raise click.Abort()
    
    # Affichage des informations
    if verbose:
        click.echo(f"📄 Fichier DSL: {dsl_file}")
        click.echo(f"🎨 Template: {template}")
        if output:
            click.echo(f"📁 Sortie: {output}")
    
    # Génération
    try:
        click.echo("🔄 Génération en cours...")
        results = generator.generate_from_dsl(
            dsl_content,
            template,
            output
        )
        
        click.echo(f"\n✅ Génération terminée!")
        click.echo(f"📊 {len(results)} fichier(s) généré(s):")
        
        for file_name in results:
            if output:
                file_path = Path(output) / file_name
                click.echo(f"   📄 {file_path}")
            else:
                click.echo(f"   📄 {file_name}")
        
    except Exception as e:
        click.echo(f"❌ Erreur lors de la génération: {e}")
        raise click.Abort()


@cli.command()
@click.argument('dsl_file', type=click.Path(exists=True))
@click.option('-o', '--output', default='generated_all', help='Dossier de base pour les sorties')
@click.option('--verbose', '-v', is_flag=True, help='Mode verbeux')
def generate_all(dsl_file, output, verbose):
    """🎯 Générer avec TOUS les templates disponibles
    
    DSL_FILE: Chemin vers le fichier DSL
    
    Crée des sous-dossiers pour chaque type de template.
    """
    generator = DSLCodeGenerator()
    templates_list = generator.list_templates()
    
    # Charger le fichier DSL
    dsl_path = Path(dsl_file)
    try:
        with open(dsl_path, 'r', encoding='utf-8') as f:
            dsl_content = f.read()
    except Exception as e:
        click.echo(f"❌ Erreur lors de la lecture du fichier: {e}")
        raise click.Abort()
    
    click.echo(f"🎯 Génération avec {len(templates_list)} templates")
    
    total_files = 0
    
    # Génération pour chaque template
    with click.progressbar(templates_list, label='� Templates') as templates:
        for template in templates:
            # Déterminer le sous-dossier
            template_name = template.replace('.ts.jinja', '').replace('-', '_')
            template_output = Path(output) / template_name
            
            try:
                results = generator.generate_from_dsl(
                    dsl_content,
                    template,
                    str(template_output)
                )
                total_files += len(results)
                
                if verbose:
                    click.echo(f"\n  📂 {template_name}: {len(results)} fichiers")
                    
            except Exception as e:
                click.echo(f"\n❌ Erreur avec {template}: {e}")
    
    click.echo(f"\n✅ Génération multi-template terminée!")
    click.echo(f"📊 {total_files} fichier(s) généré(s) au total")
    click.echo(f"📁 Résultats dans: {output}/")


@cli.command()
@click.argument('dsl_file', type=click.Path(exists=True))
def validate(dsl_file):
    """✅ Valider la syntaxe d'un fichier DSL
    
    DSL_FILE: Chemin vers le fichier DSL à valider
    """
    from src.transformer import parse_dsl_to_ast
    
    dsl_path = Path(dsl_file)
    
    try:
        with open(dsl_path, 'r', encoding='utf-8') as f:
            dsl_content = f.read()
        
        # Tenter de parser le DSL
        ast = parse_dsl_to_ast(dsl_content)
        
        # Afficher les résultats
        models_count = len(ast.get('models', []))
        total_fields = sum(len(model.get('fields', [])) for model in ast.get('models', []))
        
        click.echo(f"✅ Fichier DSL valide!")
        click.echo(f"📊 Statistiques:")
        click.echo(f"   📋 Modèles: {models_count}")
        click.echo(f"   🏷️  Champs total: {total_fields}")
        
        if models_count > 0:
            click.echo(f"📝 Modèles détectés:")
            for model in ast['models']:
                fields_count = len(model.get('fields', []))
                click.echo(f"   • {model['name']} ({fields_count} champs)")
        
    except Exception as e:
        click.echo(f"❌ Erreur de syntaxe DSL: {e}")
        raise click.Abort()


@cli.command()
def info():
    """ℹ️  Informations sur le pipeline ARC"""
    click.echo("🎯 Pipeline ARC - DSL Generator")
    click.echo("=" * 40)
    click.echo("")
    click.echo("🔍 Analyse (A):")
    click.echo("   • Parser Lark avec grammaire DSL")
    click.echo("   • Support: string, number, boolean")
    click.echo("")
    click.echo("🔄 Représentation (R):")
    click.echo("   • AST Transformer Python")
    click.echo("   • Structure dict/list normalisée")
    click.echo("")
    click.echo("⚡ Compilation (C):")
    click.echo("   • Templates Jinja2")
    click.echo("   • Génération multi-langages")
    click.echo("")
    click.echo("📁 Templates disponibles:")
    generator = DSLCodeGenerator()
    for template in generator.list_templates():
        click.echo(f"   • {template}")


if __name__ == "__main__":
    cli()
