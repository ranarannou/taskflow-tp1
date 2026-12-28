# TaskFlow — dépôt de départ
Projet pédagogique Bac+5. Le défaut temporel dans les tests et l'import inutilisé sont volontaires. Il n'y a pas de workflow CI au départ.

## Installation
Python 3.12 et Git. Créer un environnement virtuel et utiliser son interpréteur :
- Windows PowerShell : `py -3.12 -m venv .venv`, puis `.venv\Scripts\python.exe -m pip install -r requirements-dev.txt`.
- Linux : `python3.12 -m venv .venv`, puis `.venv/bin/python -m pip install -r requirements-dev.txt`.

Dans les commandes du TP, `python` désigne l'interpréteur du venv.
Lancer les tests unitaires avec `python -m pytest -m "not integration" -v`.
L'échec du test ancien dépend de la date réelle d'exécution. En 2026 il échoue.

La couche repository.py attend une connexion psycopg. Les tests d'intégration et le service PostgreSQL dans la CI sont à créer. Aucun serveur local n'est requis pour les tests unitaires.

Importer le dossier dans un dépôt GitHub autorisé par l'école ; ne pas publier de secrets ni de données réelles. Le projet est un exercice, pas une application complète avec interface.
