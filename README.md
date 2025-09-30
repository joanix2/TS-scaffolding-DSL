# 🚀 DSL Code Generator - Pipeline ARC

Un générateur de code basé sur DSL qui implémente le pipeline **ARC** (Analyse, Représentation, Compilation) avec **Lark** et **Jinja2**.

## 🎯 Concept

Ce projet démontre comment créer un DSL minimaliste qui génère du code TypeScript :

1. **📝 DSL** : Description haut niveau des modèles
2. **🔍 Analyse (A)** : Parsing avec Lark
3. **🔄 Représentation (R)** : Transformation en AST Python
4. **⚡ Compilation (C)** : Génération de code via templates Jinja

## 📁 Structure

```
dsl/
├── src/
│   ├── __init__.py
│   ├── grammar.py      # Grammaire DSL + Parser Lark
│   ├── transformer.py  # AST Transformer (R)
│   └── generator.py    # Code Generator (C)
├── templates/
│   ├── typescript-interface.ts.jinja
│   └── typescript-class.ts.jinja
├── examples/
│   └── models.dsl      # Exemple de DSL
├── output/             # Fichiers générés
├── test_dsl.py         # Script de test
├── requirements.txt
└── README.md
```

## 🛠 Installation

```bash
pip install -r requirements.txt
```

## 📝 Syntaxe DSL

```dsl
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
```

**Types supportés** : `string`, `number`, `boolean`

## 🚀 Utilisation

### 1. CLI avec Click (Recommandé)

```bash
# Aide générale
python main.py --help

# Lister les templates disponibles
python main.py templates

# Valider un fichier DSL
python main.py validate examples/models.dsl

# Générer avec un template spécifique
python main.py generate examples/models.dsl typescript-interface.ts.jinja -o generated/

# Générer avec TOUS les templates
python main.py generate-all examples/models.dsl -o all_generated/ --verbose

# Informations sur le pipeline ARC
python main.py info
```

### 2. Via Makefile

```bash
# Commandes rapides
make cli-help        # Aide CLI
make cli-info        # Pipeline ARC info
make cli-validate    # Valider DSL exemple
make cli-generate    # Génération d'exemple

# Tests traditionnels
make test           # Test de base
make demo-full      # Démo complète
```

### 3. Utilisation programmatique

```python
from src import DSLCodeGenerator

# Code DSL
dsl_code = """
model User {
  id: number
  name: string
  email: string
}
"""

# Générer du code TypeScript
generator = DSLCodeGenerator()

# Interface TypeScript
results = generator.generate_from_dsl(
    dsl_code, 
    "typescript-interface.ts.jinja",
    "output/"
)

print(results["user.ts"])
```## 📄 Templates disponibles

### Interface TypeScript (`typescript-interface.ts.jinja`)

Génère des interfaces TypeScript simples :

```typescript
export interface User {
  id: number;
  name: string;
  email: string;
}
```

### Classe TypeScript (`typescript-class.ts.jinja`)

Génère des classes complètes avec constructeur et méthodes utilitaires :

```typescript
export class User {
  public id: number;
  public name: string;
  public email: string;

  constructor(id: number, name: string, email: string) {
    this.id = id;
    this.name = name;
    this.email = string;
  }

  // + méthodes toObject() et fromObject()
}
```

## 🔧 Pipeline ARC en détail

### 🔍 **Analyse (A)** - `grammar.py`

- Parser **Lark** avec grammaire DSL
- Analyse lexicale et syntaxique
- Production d'arbre de syntaxe

### 🔄 **Représentation (R)** - `transformer.py`

- **Transformer** Lark qui convertit l'arbre
- Structure Python (dict/list) intermédiaire
- AST normalisé et utilisable

### ⚡ **Compilation (C)** - `generator.py`

- Templates **Jinja2** pour la génération
- Support multi-templates
- Sauvegarde automatique des fichiers

## 🎨 Personnalisation

### Ajouter un nouveau template

1. Créer `templates/mon-template.ext.jinja`
2. Utiliser les variables `{{ model.name }}` et `{{ model.fields }}`
3. Générer avec `generator.generate_from_dsl(dsl, "mon-template.ext.jinja")`

### Étendre la grammaire DSL

Modifier `grammar.py` pour ajouter :

- Nouveaux types (`array`, `optional`...)
- Relations (`hasMany`, `belongsTo`...)
- Métadonnées (`@validation`, `@index`...)

## 🚀 Exemples d'extensions possibles

- **Next.js API Routes** : Générer des endpoints CRUD
- **React Native Forms** : Générer des composants de formulaire
- **Prisma Schema** : Générer des modèles de base de données
- **GraphQL Schema** : Générer des types et resolvers

## 🔥 Test complet

Le script `test_dsl.py` démontre le pipeline complet :

1. ✅ Charge le DSL depuis `examples/models.dsl`
2. ✅ Parse avec la grammaire Lark
3. ✅ Transforme en AST Python
4. ✅ Génère du TypeScript via Jinja
5. ✅ Sauvegarde dans `output/`

---

🎯 **Le pipeline ARC permet une séparation claire des responsabilités et une extensibilité maximale !**
