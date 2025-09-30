"""
AST Transformer
Représentation (R) part of the ARC pipeline
Transforme l'arbre de syntaxe en structure Python utilisable
"""

from lark import Transformer
from typing import List, Dict, Any


class ModelTransformer(Transformer):
    """
    Transformateur qui convertit l'arbre de syntaxe Lark
    en structure de données Python (dict/list)
    """
    
    def start(self, items: List[Dict]) -> Dict[str, List[Dict]]:
        """Point d'entrée - liste des modèles"""
        return {"models": items}
    
    def model(self, items: List[Any]) -> Dict[str, Any]:
        """
        Transforme un modèle 
        items[0] = nom du modèle
        items[1:] = liste des champs
        """
        name = str(items[0])
        fields = items[1:]
        return {
            "name": name,
            "fields": fields
        }
    
    def field(self, items: List[Any]) -> Dict[str, str]:
        """
        Transforme un champ
        items[0] = nom du champ  
        items[1] = type du champ
        """
        return {
            "name": str(items[0]),
            "type": str(items[1])
        }


def parse_dsl_to_ast(dsl_code: str) -> Dict[str, Any]:
    """
    Parse le code DSL et retourne l'AST transformé
    
    Args:
        dsl_code: Code DSL sous forme de string
        
    Returns:
        Dict contenant la structure des modèles
    """
    from .grammar import parser
    
    # Analyse : parsing avec Lark
    tree = parser.parse(dsl_code)
    
    # Représentation : transformation en structure Python 
    transformer = ModelTransformer()
    ast = transformer.transform(tree)
    
    return ast
