Exercice 4 - Docker Compose : premier projet

Q1. Docker met en cache chaque étape du Dockerfile. En copiant requirements.txt et en installant les dépendances avant app.py, Docker réutilise le cache et évite de tout réinstaller à chaque fois qu'on modifie uniquement le code Python.

Q2. Oui, le compteur est conservé après docker compose down puis up, car docker compose down supprime les conteneurs et le réseau mais garde le volume nommé redis-data.

Q3. Non, le compteur est remis à zéro (repart à 1), parce que l'option -v supprime aussi les volumes nommés du projet, ce qui efface les données de Redis.

Q4. Docker Compose crée automatiquement un réseau dédié pour le projet sur lequel les deux conteneurs sont connectés. Grâce au DNS interne de Docker, le nom du service redis est résolu directement vers l'adresse IP du conteneur Redis.

Q5. La commande échoue avec une erreur de conflit de port (port 5000 déjà utilisé), car deux conteneurs web ne peuvent pas écouter en même temps sur le même port 5000 de la machine hôte.
