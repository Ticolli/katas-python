# Katas Python 🐍

Dépôt de mes katas de programmation en Python.
Chaque kata est accompagné de sa solution et de ses tests pytest.

## Stack

**-** Python 3.13
**-** pytest

## Structure

kata-NNN-nom/
├── kata.py        → solution
├── test_kata.py   → tests pytest
└── README.md      → énoncé + analyse

## Lancer les tests

```bash
# Tous les katas
python -m pytest

# Un kata spécifique
python -m pytest kata-001-fizzbuzz/

# Avec détail
python -m pytest -v
```

## Katas complétés

| #   | Nom               | Difficulté | Concepts                          |
| --- | ----------------- | ----------- | --------------------------------- |
| 001 | Jeu de la vie     | ⭐          | Interface et algo                 |
| 002 | FizzBuzz          | ⭐          | Modulo, conditions                |
| 003 | String Calculator | ⭐⭐        | Regex, gestion d'erreurs, parsing |

## Ce que je travaille

- Algorithmie et structures de données
- TDD avec pytest
- Complexité temporelle et spatiale
