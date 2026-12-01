
# Exercice 3 

Q1. Rôle des réseaux Docker :
- bridge : réseau par défaut qui isole les conteneurs tout en leur permettant de communiquer entre eux via leur IP et d'accéder à internet.
- host : supprime l'isolation réseau, le conteneur utilise directement l'adresse IP et les ports de la machine hôte.
- none : coupe totalement le réseau pour le conteneur (aucune interface réseau, isolation complète).

Q2. Sur le réseau bridge par défaut, Docker n'active pas de serveur DNS interne entre les conteneurs. Ils ne peuvent donc pas se trouver par leur nom, uniquement par leur adresse IP.

Q3. Quand on crée un réseau personnalisé (tp-net), Docker active automatiquement un DNS intégré qui résout le nom de chaque conteneur vers son adresse IP.

Q4. Les deux conteneurs sont connectés au même réseau Docker (tp-net), donc ils communiquent directement entre eux en interne sans avoir besoin de passer par la machine hôte.

Q5. Non, la page n'est pas accessible depuis le navigateur de l'hôte parce qu'aucun port du conteneur n'a été publié vers l'hôte avec l'option -p.

Q6. L'accès par nom de conteneur sert uniquement à la communication interne entre conteneurs sur un même réseau Docker. L'accès par port publié (-p) permet d'exposer le service vers l'extérieur pour y accéder depuis la machine hôte.

Q7. Dans une application réelle, isoler les réseaux améliore la sécurité en limitant qui peut parler à qui. Par exemple, on empêche un conteneur exposé sur internet d'accéder directement à la base de données, qui reste cachée sur un réseau interne privé.

Schéma des réseaux (Partie E) :

1) État initial et après déconnexion (ping échoue) :

![Shema Partie E 1](ex3/image_shema_main1.jpg)

2) Pendant la connexion temporaire avec docker network connect (ping réussit) :
 ![Shema Partie E 2](ex3/image_shema_main2.webp)
