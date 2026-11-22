# Tester des validateurs avec Z3 Strings et regex

Projet individuel du cours d'Intelligence Artificielle (IA symbolique, SMT).
Auteur : <ton nom> · Rendu : 24 novembre 2026

## Objectif

Spécifier quatre formats (plaque SIV, IPv4, NIR, email) avec la théorie des
chaînes de Z3, générer automatiquement des entrées valides et invalides, et
les confronter à des regex de production pour trouver des bugs de validation.

## Installation

Avec uv (environnement créé par PyCharm) :

    uv pip install -r requirements.txt

Ou avec pip :

    python -m venv .venv
    .venv\Scripts\activate
    python -m pip install -r requirements.txt

## Utilisation

    python -m pytest -v --timeout=300   # tests unitaires (1 à 2 minutes)
    python main.py            # génération, confrontation, rapport
    python diagnostic.py      # vérifie une entrée règle par règle

Les résultats sont écrits dans `resultats/divergences.csv` et
`resultats/resume.md`. La démonstration est dans `notebooks/demo.ipynb`.

## Structure

- `src/specs/` : les quatre spécifications Z3
- `src/generateur.py` : entrées valides, quasi-valides et mutantes
- `src/cibles.py` : regex et parseurs testés
- `src/harness.py` : comparaison avec Z3 comme référence
- `src/rapport.py`, `src/mesures.py` : export et temps de résolution
- `diagnostic.py` : outil de débogage des spécifications
- `tests/` : tests pytest
- `rapport/` : rapport final

## Remarque

La spécification IPv4 est écrite uniquement avec des expressions régulières.
Une première version utilisait des variables auxiliaires et `StrToInt` :
Z3 tournait alors sans fin (plus de 13 minutes) lors de la génération des
quasi-valides. Ce point est discuté dans la partie « Limites » du rapport.

## Références

- Czerwinski et al., Strings in SMT, 2021
- Documentation Z3 (théorie des chaînes)
- CoursIA : notebooks Z3-03 et Z3-04