
# Exercice 2 

Q1. Le fichier a été écrit directement dans le conteneur. Quand on supprime le conteneur avec docker rm, tout ce qu'il contient est effacé avec lui.

Q2. Oui, le fichier est toujours là parce qu'un volume nommé est géré à part par Docker et survit à la suppression du conteneur.

Q3. Un conteneur serveur web qui écrit ses logs dans un volume, et un deuxième conteneur qui lit ce même volume en parallèle pour les analyser ou les sauvegarder.

Q4. Oui, le changement est visible directement sans redémarrer, car le bind mount relie en direct le dossier de notre machine au conteneur.

Q5. La commande échoue parce que le dossier a été monté en lecture seule (:ro), donc le conteneur n'a pas le droit d'écrire dedans.

Q6. Différences entre volume nommé et bind mount :
- Gestion : le volume nommé est géré par Docker, alors que le bind mount est géré par l'utilisateur sur sa machine.
- Emplacement : le volume nommé est stocké dans le répertoire interne de Docker (/var/lib/docker/volumes/), tandis que le bind mount peut être placé n'importe où sur l'hôte.
- Cas d'usage : les volumes nommés servent surtout à sauvegarder les données d'une base de données, et les bind mounts servent en développement pour modifier le code en direct.

Q7. Oui, les données (Amine et Lina) sont toujours là. Supprimer le conteneur ne supprime pas le volume pgdata, qui est simplement rattaché au nouveau conteneur.

Q8. Il est stocké dans /var/lib/docker/volumes/pgdata/_data sur la machine hôte.

Étape 12 Commande de sauvegarde :
```
docker run --rm -v pgdata:/data:ro -v "$(pwd)":/backup alpine tar czf /backup/archive.tgz -C /data .
```
