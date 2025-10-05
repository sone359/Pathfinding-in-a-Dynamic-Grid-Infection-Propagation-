# Recherche de trajet dans une grille dynamique (propagation d'infection)

## Description

Ce projet personnel en Python 3 se place dans un contexte imaginaire de zone de guerre bactériologique ou de secourisme en milieu contaminé ou radioactif. L'objectif est de déterminer s'il existe un chemin sûr pour se déplacer d'un point de départ à un point d'arrivée dans une **grille dynamique** représentant une zone, en évitant les zones contaminées qui se propagent avec le temps. Si un tel chemin existe, le programme doit le trouver et l'afficher.

Ce projet repose sur une recherche de chemin dans un **espace-état dynamique**, en utilisant les algorithmes **A* et Dijkstra**, adaptés ici à un environnement dont les conditions évoluent dans le temps.

Le programme est conçu pour être exécuté en ligne de commande, prenant le fichier texte en argument et affichant le résultat directement dans la console. Il retourne un code de sortie 0 si un chemin est trouvé et 1 sinon.

Le programme lit une grille depuis un fichier texte, où chaque ligne doit avoir la même longueur, un seul personnage doit être présent et chaque caractère représente un type de case.

| Caractère | Signification                                     |
| --------- | ------------------------------------------------- |
| `C`       | Position du personnage (départ) – un seul attendu |
| `T`       | Case de sortie – une ou plusieurs possibles       |
| `I`       | Case infectée dès l’étape 0                       |
| `X`       | Obstacle infranchissable                          |
| `.`       | Case vide et franchissable                        |

*Des exemples de grilles valides sont disponibles dans le dossier `grids/`.*


## Utilisation

Ouvrez une console et tapez les instructions suivantes :

    python main.py grids/grid1.txt

Vous devrez remplacer main.py par le chemin correct si vous n'êtes pas à l'emplacement où se trouve main.py et grids/grid1.txt par le chemin de la grille à traiter.

En appelant le programme sans paramètre, le programme déclarera une erreur.

Si vous appelez le programme avec plus d'un paramètre, il vérifiera si les termes "debug" et/ou "dijkstra" en font parti. Tous les autres arguments seront ignorés.

Si "dijkstra" fait parti des arguments, se recherche de chemin dans la grille se fait par le biais d'un algorithme de Dijkstra, ce qui garantie un chemin parmi les plus courts chemins mais augmente en moyenne significativement le nombre d'itération avant la découverte d'un chemin.

Comparaison :

    python test5.py grids/grid1.txt
    RDDDDRRRRRRRRRRRDDDRRDL
    python test5.py grids/grid1.txt dijkstra
    RRRRDRDDDRDDRRDRRRDRR

Si "debug" fait parti des arguments, un mode interactif est déclenché pour permettre de visualiser étape par étape les itérations de l'algorithme sur la grille et de vérifier son bon fonctionnement.
Est affiché pour chaque itération :
- Le numéro de l'itération
- L'étape à laquelle est la grille, concernant notamment l'évolution des cases infectées
- La grille telle qu'elle est à cet étape avec le déplacement du joueur testé, chaque case étant représentée par un caractère décrivant son état (I pour "infecté", T pour "sortie", C pour "personnage", X pour "obstacle" et . pour les cases vides) et un caractère décrivant son état de parcours (O si la case fait parti du chemin actuel, ° si la case a été parcouru mais qu'elle ne fait pas parti du chemin actuel, . si la case est connue mais qu'elle n'a pas été traversée et - sinon.)

Ce mode est disponible pour l'utilisation classique de A* comme pour l'utilisation de dijkstra et permet notamment de vérifier la différence entre ces deux algorithme en terme de nombre d'itérations.

Exemple :

    python test5.py grids/grid1.txt debug
    Iteration 0 | Step 0
    X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-
    X-.-.-.-.-.-.-.-I-.-.-.-.-.-.-.-.-.-.-X-
    X-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-X-
    X-.-.-.-.-.-.-.-.-.-.-.-.-.-T-.-.-.-.-X-
    X-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-X-
    X-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-X-
    X-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-X-
    X-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-X-
    X-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-X-
    X-.-CO.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-X-
    X-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-X-
    X-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-X-
    X-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-X-
    X-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-X-
    X-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-X-
    X-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-X-
    X-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-X-
    X-.-.-.-.-.-.-.-.-.-.-.-.-.-.-T-.-.-.-X-
    X-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-X-
    X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-
    Press any key to continue...
    Iteration 1 | Ctep 1
    X-X-X-X-X-X-X-X-I-X-X-X-X-X-X-X-X-X-X-X-
    X-.-.-.-.-.-.-I-I-I-.-.-.-.-.-.-.-.-.-X-
    X-.-.-.-.-.-.-.-I-.-.-.-.-.-.-.-.-.-.-X-
    X-.-.-.-.-.-.-.-.-.-.-.-.-.-T-.-.-.-.-X-
    X-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-X-
    X-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-X-
    X-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-X-
    X-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-X-
    X-.-CO.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-X-
    X-...O...-.-.-.-.-.-.-.-.-.-.-.-.-.-.-X-
    X-.-...-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-X-
    X-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-X-
    X-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-X-
    X-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-X-
    X-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-X-
    X-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-X-
    X-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-X-
    X-.-.-.-.-.-.-.-.-.-.-.-.-.-.-T-.-.-.-X-
    X-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-X-

    ...

    Iteration 131 | Step 23
    I-I-I-I-I-I-I-I-I-I-I-I-I-I-I-I-I-I-I-I-
    I-I-I-I-I-I-I-I-I-I-I-I-I-I-I-I-I-I-I-I-
    I-I-I-I-I-I-I-I-I-I-I-I-I-I-I-I-I-I-I-I-
    I-I°I°I°I-I-I-I-I-I-I-I-I-I-I-I-I-I-I-I-
    I-I.I°I°I°I-I-I-I-I-I-I-I-I-I-I-I-I-I-I-
    I-I.I°I°I°I°I-I-I-I-I-I-I-I-I-I-I-I-I-I-
    I-I-I.I°I°I°I°I-I-I-I-I-I-I-I-I-I-I-I-I-
    I-I.I°I°I°I°I°I°I-I-I-I-I-I-I-I-I-I-I-I-
    I-I°I°I°I°I°I°I°I°I°I°I°I.I-I-I-I-I-I-I-
    I-I°IOIOI°I°I°I°I°I°I.I°I.I-I-I-I-I-I-I-
    I-I.I°IOI°I.I°I°I.I.I-I.I-I-I-I-I-I-I-I-
    I-I-I.IOI°I.I°I°I°I.I-I-I-I-I-I-I-I-I-I-
    I-I-I.IOI°I.I°I.I.I.I.I°I°I°I.I°I.I-I-I-
    I-I.I°IOIOIOIOIOIOIOIOIOIOIOIOI°I°I.I-I-
    I-I-I.I°I°I°I°I°I°I°I°I°I°I°IOI°I°I.I-X-
    I-I-I.I°I°I°I°I°I°I°I°I°I°I°IOI°I.I-.-X-
    I-I.I°I°I°I.I°I.I.I°I°I°I°I°IOIOIO...-X-
    X-I-I.I°I°I.I°I.I-I.I°I°I°I°I.CO.O...-X-
    X-.-I-I.I.I-I.I-I-I.I°I°I.I°I..-...-.-X-
    X-X-X-I-I-I-I-I-I-I-I-I-I-I-X-X-X-X-X-X-
    Press any key to continue...
    RDDDDRRRRRRRRRRRDDDRRDL

    python test5.py grids/grid1.txt debug dijkstra
    Iteration 0 | Step 0
    X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-
    X-.-.-.-.-.-.-.-I-.-.-.-.-.-.-.-.-.-.-X-
    X-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-X-
    X-.-.-.-.-.-.-.-.-.-.-.-.-.-T-.-.-.-.-X-
    X-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-X-
    X-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-X-
    X-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-X-
    X-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-X-
    X-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-X-
    X-.-CO.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-X-
    X-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-X-
    X-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-X-
    X-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-X-
    X-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-X-
    X-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-X-
    X-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-X-
    X-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-X-
    X-.-.-.-.-.-.-.-.-.-.-.-.-.-.-T-.-.-.-X-
    X-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-X-
    X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-
    Press any key to continue...
    Iteration 1 | Step 1
    X-X-X-X-X-X-X-X-I-X-X-X-X-X-X-X-X-X-X-X-
    X-.-.-.-.-.-.-I-I-I-.-.-.-.-.-.-.-.-.-X-
    X-.-.-.-.-.-.-.-I-.-.-.-.-.-.-.-.-.-.-X-
    X-.-.-.-.-.-.-.-.-.-.-.-.-.-T-.-.-.-.-X-
    X-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-X-
    X-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-X-
    X-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-X-
    X-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-X-
    X-.-...-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-X-
    X-CO.O...-.-.-.-.-.-.-.-.-.-.-.-.-.-.-X-
    X-.-...-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-X-
    X-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-X-
    X-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-X-
    X-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-X-
    X-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-X-
    X-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-X-
    X-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-X-
    X-.-.-.-.-.-.-.-.-.-.-.-.-.-.-T-.-.-.-X-
    X-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-X-
    X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-
    Press any key to continue...

    ...

    Iteration 213 | Step 21
    I-I-I-I-I-I-I-I-I-I-I-I-I-I-I-I-I-I-I-I-
    I-I-I-I-I-I-I-I-I-I-I-I-I-I-I-I-I-I-I-I-
    I-I°I°I-I-I-I-I-I-I-I-I-I-I-I-I-I-I-I-I-
    I-I°I°I°I-I-I-I-I-I-I-I-I-I-I-I-I-I-I-I-
    I-I°I°I°I°I-I-I-I-I-I-I-I-I-I-I-I-I-I-I-
    I-I°I°I°I°I°I-I-I-I-I-I-I-I-I-I-I-I-I-I-
    I-I°I°I°I°I°I°I-I-I-I-I-I-I-I-I-I-I-I-I-
    I-I°I°I°I°I°I°I°I-I-I-I-I-I-I-I-I-I-I-I-
    I-I°I°I°I°I°I°I°I°I°I°I°I°I°I°I°I°I°I°I-
    I-I°IOIOIOIOIOI°I°I°I°I°I°I°I°I°I°I°I°I-
    I-I°I°I°I°I°IOIOI°I°I°I°I°I°I°I°I°I°I°I-
    I-I°I°I°I°I°I°IOI°I°I°I°I°I°I°I°I°I°I°I-
    I-I°I°I°I°I°I°IOI°I°I°I°I°I°I°I°I°I°I°X-
    I-I°I°I°I°I°I°IOIOI°I°I°I°I°I°I°I°I°.°X-
    I-I°I°I°I°I°I°I°IOI°I°I°I°I°I°I°I°.°..X-
    X-I°I°I°I°I°I°I°IOIOIOI°I°I°I°I°.°.°..X-
    X-.°I°I°I°I°I°I°I°I°IOIOIOIOI°.°.°...-X-
    X-.°.°I°I°I°I°I°I°I°I°I°I°IO.OCO...-.-X-
    X-.°.°.°I°I°I°I°I°I°I°I°I°.°.°...-.-.-X-
    X-X-X-X-X-I-I-I-I-I-I-I-X-X-X-X-X-X-X-X-
    Press any key to continue...
    RRRRDRDDDRDDRRDRRRDRR

## Contexte de développement

Le projet a été conçu comme une démonstration technique pour un client fictif, avec des exigences spécifiques en termes de performance et de livrables, afin de m'exercer à la mise en place d'une solution algorithmique efficace dans un contexte de développement logiciel en python suite à une longue période à développer dans d'autres langages.

Le projet se place donc dans le cadre d'un traitement automatisé sur un ensemble de fichiers texte représentant des grilles, avec pour objectif de développer un script permettant de trouver une trajectoire permettant au personnage d'atteindre une sortie sans être infecté.  
Le personnage est représenté par un C, les sorties par un T, les cases infectées par un I et des obstacles, infranchissables par le personnage, par un X. Toute autre case est représentée par un point.

Le traitement est automatisé, avec un utilisateur logiciel et probablement interne. Ce traitement sera réalisé sur un serveur Linux et le script devra donc pouvoir être appelé en ligne de commande en prenant un fichier texte en argument, en affichant une solution si elle existe et en terminant avec le exit code 0 si c'est le cas et 1 sinon.

Une bonne performance en temps et en mémoire de la solution est visée.

## Architecture

### Stratégie de développement

Dans un projet de recherche de chemin comme celui-ci, trois critères s'opposent quand au choix de la solution et de sa mise
en oeuvre :
- La performance en temps
- La performance en mémoire
- L'admissibilité de l'algorithme (garantie de toujours trouver
un des chemins les plus courts)

Puisque ni la performance en temps ni la performance en mémoire ne sont des critères absolus dans le cadre de ce projet, la performance en temps a été privilégiée car le programme est destiné à être exécuté sur un serveur Linux, où la mémoire est moins limitée.

En conséquent, voici la stratégie qui a été choisie :
1) Lecture et conversion de la grille sous forme de graphe
2) Application d'un algorithme A* pour trouver un chemin s'il en existe
3) Affichage de la trajectoire en cas de succès

Etant donné la priorisation de la vitesse sur l'admissibilité de la solution, l'algorithme A* a été privilégié. Toutefois, s'il s'avère nécessaire d'obtenir le plus court chemin, un paramètre en ligne de commande permettra d'appliquer l'algorithme de Dijkstra, qui est un cas particulier de l'algorithme A*. Il est toutefois à noter qu'il ne s'agit pas de la meilleure implémentation d'algorithme de Dijkstra puisque certains résultats nécessaire à A* seront produits inutilement.

Un autre élément à prendre en compte au cours du développement de cette solution est la nature dynamique de la grille. A chaque tour, l'infection se propage sur les cases adjacentes, ce qui modifie les cases accessibles et en particulier peut supprimer des sorties. Pour prendre en compte cette caractéristique, il a été décidé de mettre en cache l'état de chaque case et les cases de sortie pour chaque étape déjà rencontrée. Comme décidé plus haut, ce choix privilégie le temps en réduisant le nombre d'opérations nécessaires face au coût en mémoire, augmenté de par la mise en cache de ces informations.

### Architecture fonctionnelle

#### Vue logique

![Vue logique](public/diagramme_organisation_fonctionnelle.png "Vue logique")

#### Vue de processus

Le programme s'exécute sur un seul thread et processus et toutes les tâches sont effectuées de manières séquentielles.

La vue de processus est donc linéaire et donne ceci :

![Vue de processus](public/diagramme_vue_processus.png "Vue de processus")

### Architecture technique

Afin de limiter les éléments inutiles et de simplifier l'architecture du code, il a été choisi de ne pas utiliser une librairie de modélisation de graphe mais de développer à la place une classe Node et une classe Graph utilisant la classe Node, chacune au sein d'un module dédié. Cette démarche permet de spécialiser les noeuds comme une représentation d'une case dans la grille sans passer par l'héritage, ce qui rend le code moins générique mais plus efficace.

La librairie typing est utilisée afin de permettre de vérifier la cohérence du code via mypy et d'offrir une meilleure lisibilité et une maintenance plus aisée du code.

La classe deque de la librairie collections et la librairie heapq sont aussi utilisées, la deque comme file et heapq pour mettre en place une file prioritaire sous forme de tas binaire, permettant un accès au plus petit élément (ici le noeud permettant la distance estimée départ-sortie la plus petite) en O(1).

Enfin, la librairie sys est utilisée pour récupérer les chemins du fichier à traiter. Comme deque, elle a été choisie car elle est standarde, générique et stable.

L'utilisation de librairie standardes permet de limiter les dépendances externes et donc de simplifier l'installation et l'utilisation du programme, fonctionnel sur toute machine disposant d'une installation standarde de python 3, peu importe son OS.

Concernant l'architecture du programme, voici les éléments la constituant :

![Vue logique](public/diagramme_organisation_fonctionnelle.png "Vue logique")

Le déroulé détaillé du programme en fonctionnement est le suivant :

1) Le programme vérifie qu'un chemin correspondant à une fichier texte a bien été passé en premier argument. Si ce n'est pas le cas, il déclenche une erreur. 

2) Le fichier passé en paramètre est lu et importé sous la forme d'un objet de la classe Graph. A ce moment, il vérifie que le contenu du fichier correspond bien à une grille valide, créé un objet de type Node pour chaque case de la grille, en lui associant notamment ses coordonnées et ses voisins avec le déplacement à effectuer pour les rejoindre, et initialise notamment le noeud correspondant à la case du personnage et les noeuds correspondant pour cet étape aux cases de sortie.

3) Le programme vérifie ensuite si les arguments passés correspondent au mode dijkstra et/ou au mode debug et appelle la méthode du graphe nommée "a_star" avec les arguments correspondant si nécessaire.

4) a_star initialise la liste des noeuds visités (closed_list) comme une file avec deque et la liste des noeuds connus (open_list) comme un tas binaire dont le premier élément est le noeud de départ du personnage.

5) Tant que open_list est non vide, on effectue les actions suivantes pour le noeud permettant le chemin estimé le plus court entre le départ et un des noeuds d'arrivée.
    1) Mettre la grille à l'étape du noeud sélectionné
    2) Vérifier s'il y a encore des cases d'arrivée qui ne sont pas infectées. Si ce n'est pas le cas, terminer l'itération.
    3) Si le mode debug est activé, afficher la grille et les infromations contextuelles (itération et étape) et attendre une entrée de l'utilisateur
    4) Vérifier si le personnage a atteint un noeud d'arrivée. Si c'est le cas, déterminer l'itinéraire à suivre en remantant à travers les parents du noeud d'arrivée atteint, l'afficher et terminer avec un exit code 0.
    5) Sinon, pour chaque voisin du noeud sélectionné qui n'a pas déjà été visité ou connu à un coût aussi bas, c'est à dire qui n'est ni dans closed_list, ni dans open_list ou associé à un coût plu haut, faire :
        1) Définir le coût du voisin comme le coût du noeud sélectionné plus 1 (car il faut toujours un unique déplacement pour passer d'une case à une autre)
        2) Définir le coût total du voisin comme la somme de son coût, c'est à dire le nombre de déplacement nécessaire pour aller du départ à ce voisin, et du coût estimé pour aller du voisin à un noeud d'arrivée, calculé approximativement à partir d'une heuristique. Cette heuristique est la distance de manhattan par défaut (somme de l'absisse et de l'ordonnée) mais elle est f(node) = 0 si on est en mode dijkstra.
        3) Définir le parent du voisin comme la case sélectionnée.
        4) Définir l'étape courante du voisin à l'étape actuelle + 1. 
        5) Ajouter le noeud à open_list.
    6) Appeler la méthode end_step pour finir l'étape actuelle, en mettant à jour la grille et la liste des noeuds d'arrivée pour l'étape suivante après avoir propagé l'état "infected" sur les cases voisines avec la méthode propagate. A noter que l'état de chaque case et la liste des noeuds d'arrivée est mise en cache pour chaque étape déjà rencontrée et que propagate, qui appelle la méthode propagate de chaque noeud, n'effectue les calculs que dans le cas où l'étape n'a jamais été rencontrée.

6) Si aucun chemin n'a été trouvé, le programme se termine avec l'exit code 1.

## Plan de validation

Trois éléments sont à vérifier dans ce projet :

- Le fonctionnement interne des modules (méthodes et fonctions)
- La validité de la recherche de chemin (exit code à 0 lorsqu'un chemin est trouvé et à 1 lorsqu'aucun chemin n'est trouvé)
- La validité du chemin affiché le cas échéant

La majorité des méthodes et fonctions sont dotées de tests unitaires sous la forme de doctests. Pour vérifier leur fonctionnement et la cohérence des données qu'elles renvoient, il suffit donc d'entrer dans la console :

    python -m doctest -v node.py
    python -m doctest -v graph.py

Ces tests permettent notamment de vérifier si le programme trouve un chemin lorsqu'il en existe un et n'en trouve pas lorsqu'il n'en existe pas en ayant préalablement vérifié manuellement son existence sur la grille testée.

Toutefois, il ne vérifient pas si la suite de directions à suivre affichée est correcte. Il est donc nécessaire de le vérifier manuellement, en suivant direction par direction le chemin sur la grille concernée tout en simulant la progression du feu, là aussi manuellement.

## Auteur

Simon Biffe

## Date de la dernière modification

26/04/2024