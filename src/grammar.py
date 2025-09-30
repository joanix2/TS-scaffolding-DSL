"""
DSL Grammar Definition using Lark
Analyse (A) part of the ARC pipeline
"""

from lark import Lark
from pathlib import Path

def create_parser():
    """Créer le parser Lark avec notre grammaire DSL depuis fichier .lark"""
    # Chemin vers le fichier de grammaire
    grammar_file = Path(__file__).parent.parent / "grammar" / "dsl.lark"
    
    # Charger la grammaire depuis le fichier
    with open(grammar_file, 'r', encoding='utf-8') as f:
        dsl_grammar = f.read()
    
    return Lark(dsl_grammar, start="start")

# Instance globale du parser
parser = create_parser()
