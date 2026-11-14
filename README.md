# Tester des validateurs avec Z3 Strings et regex

Projet individuel du cours d'Intelligence Artificielle (IA symbolique, SMT).
Auteur : <ton nom> · Rendu : 24 novembre 2026

## Objectif

Spécifier quatre formats (plaque SIV, IPv4, NIR, email) avec la théorie des
chaînes de Z3, générer automatiquement des entrées valides et invalides, et
les confronter à des regex de production pour trouver des bugs de validation.

## Installation

    conda create -n z3proj python=3.11 -y
    conda activate z3proj
    pip install -r requirements.txt

## Utilisation

    pytest              # tests unitaires
    python main.py      # génération, confrontation, rapport

Les résultats sont écrits dans `resultats/divergences.csv` et
`resultats/resume.md`. La démonstration est dans `notebooks/demo.ipynb`.

## Structure

- `src/specs/` : les quatre spécifications Z3
- `src/generateur.py` : entrées valides, quasi-valides et mutantes
- `src/cibles.py` : regex et parseurs testés
- `src/harness.py` : comparaison avec Z3 comme référence
- `src/rapport.py`, `src/mesures.py` : export et temps de résolution
- `tests/` : tests pytest
- `rapport/` : rapport final

## Références

- Czerwinski et al., Strings in SMT, 2021
- Documentation Z3 (théorie des chaînes)
- CoursIA : notebooks Z3-03 et Z3-04