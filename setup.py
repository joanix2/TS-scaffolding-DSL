#!/usr/bin/env python3
"""
Setup script pour installer DSL Generator comme commande globale
"""

from setuptools import setup, find_packages
from pathlib import Path

# Lire le README
this_directory = Path(__file__).parent
long_description = (this_directory / "README.md").read_text(encoding='utf-8')

setup(
    name="dsl-generator",
    version="1.0.0",
    description="🚀 Générateur de code DSL avec pipeline ARC (Analyse, Représentation, Compilation)",
    long_description=long_description,
    long_description_content_type="text/markdown",
    author="DSL Team",
    author_email="dsl@example.com",
    url="https://github.com/example/dsl-generator",
    
    packages=find_packages(),
    include_package_data=True,
    
    install_requires=[
        "lark",
        "jinja2", 
        "click",
    ],
    
    entry_points={
        "console_scripts": [
            "dslgen=main:cli",
        ],
    },
    
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Code Generators",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    
    python_requires=">=3.8",
    
    package_data={
        "": ["grammar/*.lark", "templates/*.jinja", "examples/*.dsl"],
    },
    
    zip_safe=False,
)
