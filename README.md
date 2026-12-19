# Préparer son environnement de dev

[![CI](https://github.com/angeteou222-rgb/preparer-son-env-dev/actions/workflows/ci.yml/badge.svg)](https://github.com/angeteou222-rgb/preparer-son-env-dev/actions/workflows/ci.yml)

## C'est quoi ?

Mon projet du module « Préparer son environnement de développement » (B1 SIN).
Un petit projet Python avec un venv, un Dev Container, Docker, et des vérifications
automatiques (black, pylint, pytest, pre-commit et GitHub Actions).

- `src/main.py` : interroge GitHub et affiche le code de réponse (200 = tout va bien)
- `src/calcul.py` : calcule la moyenne d'une liste de notes
- `tests/` : les tests pytest
- `labs/demo-npm` et `labs/demo-maven` : les TP 2.2 (Node) et 2.3 (Java)

## Comment l'installer ?

Je suis sur Mac (c'est pareil sur Linux). Il faut Python 3.12 et Git.

Sans conteneur :

```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pre-commit install
```

Le `.venv` n'est pas sur GitHub : chacun le recrée avec `pip install -r requirements.txt`.

Avec le Dev Container : ouvrir le dossier dans VS Code, puis Cmd+Shift+P →
« Dev Containers: Reopen in Container » (il faut Docker Desktop).

Avec Docker :

```
docker build -t mon-app .
docker run --rm mon-app
```

## Quelles commandes utiliser ?

| Je veux… | Commande |
|---|---|
| Lancer le programme | `python src/main.py` |
| Lancer les tests | `pytest -v` |
| Vérifier le code | `pylint src` |
| Tout vérifier | `pre-commit run --all-files` |
