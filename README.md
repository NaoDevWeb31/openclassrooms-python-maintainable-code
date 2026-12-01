# Écrivez du code Python maintenable

Exercices et travaux pratiques du cours « Écrivez du code Python maintenable » proposé par [OpenClassrooms](https://openclassrooms.com/fr/courses/7160741-ecrivez-du-code-python-maintenable).

**Statut :** cours terminé.

## Objectifs du cours

- Appliquer les conventions et le guide de style PEP 8 pour écrire du code Python propre et lisible.
- Améliorer la qualité, la compréhension et la maintenabilité du code.
- Utiliser des outils d'analyse statique (linters) pour identifier les problèmes de qualité.
- Résoudre des problèmes de programmation courants avec les design patterns Python.
- Comprendre et appliquer les principes SOLID pour concevoir un code modulaire et évolutif.

## Contenu du repository

Ce repository contient les fichiers et exercices fournis par OpenClassrooms pour accompagner la formation, ainsi que mes fichiers personnels d'apprentissage et un projet pratique de création d'un jeu de cartes.

```text
├── cours/
├── exercices/
├── jeu-de-carte/
├── .gitignore
└── README.md
```

- `cours/` : notes de cours et exemples de code.
- `exercices/` : exercices fournis par OpenClassrooms et implémentations personnelles.
- `jeu-de-carte/` : projet pratique de création d'un jeu de 52 cartes.

## Projet pratique — Jeu de cartes

Le dossier `jeu-de-carte/` contient un projet pédagogique de création d'un jeu de cartes, conçu pour mettre en pratique l'architecture MVC (Modèle-Vue-Contrôleur) et les principes SOLID.

La version initiale du projet est issue du commit [`591cc67`](https://github.com/OpenClassrooms-Student-Center/ecrivez-du-code-python-maintenable-jeu-de-carte/commit/591cc67afd26bdaf9226f4ec58e185fb653f92bb) du dépôt complémentaire OpenClassrooms, correspondant à la création du modèle `Card` (P3C5S1).

Ce projet illustre la construction progressive d'une application Python et l'application des bonnes pratiques de conception et de maintenabilité du code.

L'ensemble des étapes d'intégration du projet abordées dans le cours a été réalisé.

### Architecture et conception

L'architecture finale du projet repose sur la séparation des responsabilités entre les modèles, le contrôleur, les vues et la stratégie d'évaluation.

```text
jeu-de-carte/
├── controllers/
│   ├── base.py
│   └── evaluate.py
├── models/
│   ├── card.py
│   ├── deck.py
│   └── player.py
├── views/
│   ├── base.py
│   ├── broadcast.py
│   ├── internet.py
│   └── player.py
├── main.py
└── requirements.txt
```

_Arborescence simplifiée des principaux fichiers du projet._

Les principales notions mises en pratique sont :

- Architecture MVC (Modèle-Vue-Contrôleur).
- Principe de responsabilité unique (Single Responsibility Principle — SRP).
- Principe ouvert/fermé (Open/Closed Principle — OCP).
- Principe de ségrégation des interfaces (Interface Segregation Principle — ISP).
- Principe d'inversion des dépendances (Dependency Inversion Principle — DIP).
- Patron de conception Stratégie (Strategy Design Pattern).
- Patron de conception Façade (Facade Design Pattern).
- Injection de dépendances (Dependency Injection).
- Composition d'objets, encapsulation, délégation et découplage.
- Contrats comportementaux implicites (Duck Typing).

Le principe de substitution de Liskov (Liskov Substitution Principle — LSP) est également abordé dans le cours, sans étape d'intégration spécifique dans le projet de jeu de cartes.

### Fonctionnement du jeu

Le jeu permet :

- D'inscrire jusqu'à cinq joueurs.
- De mélanger le paquet et de distribuer une carte à chaque joueur.
- D'afficher les cartes face cachée, puis de les retourner.
- D'évaluer les cartes selon leur rang et leur couleur.
- De diffuser le résultat dans trois vues : joueur, télévision et Internet.
- De reconstituer le paquet pour lancer une nouvelle partie ou quitter le jeu.

Les vues télévision et Internet sont simulées dans le terminal.

### Exécution

Depuis la racine du repository, avec l'environnement virtuel Python activé :

```bash
python jeu-de-carte/main.py
```

### Dépendances

Le fichier `jeu-de-carte/requirements.txt` d'origine est conservé à titre de référence.

Les versions historiques des outils de développement qui y sont déclarées ne sont pas utilisées. Le projet s'appuie sur l'environnement virtuel Python et les outils de développement configurés pour ce repository.

L'exécution du jeu ne nécessite aucune bibliothèque externe supplémentaire. Les tests ont été réalisés avec Python 3.12.7.

### Tests fonctionnels

Une campagne de tests manuels et déterministes a été réalisée afin de vérifier le fonctionnement du jeu après les différentes refactorisations.

Les vérifications ont notamment porté sur :

- Le lancement du jeu et la résolution des imports.
- L'inscription des joueurs et le respect de la limite de cinq participants.
- La distribution et le retournement des cartes.
- Le fonctionnement des trois vues.
- L'évaluation du gagnant.
- Le lancement d'une nouvelle partie et la sortie du jeu.
- Les cas limites avec zéro ou un joueur.
- La validation des objets ajoutés à la main d'un joueur.

Les scénarios nominaux ont permis de vérifier le fonctionnement général de l'application et de son architecture. Les tests complémentaires ont également mis en évidence plusieurs limites du code pédagogique.

### Limites connues

| Référence | Description                                                                                                                                                                |
| --------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| ANO-01    | Incohérences dans la définition des couleurs et des rangs des cartes : présence de `diamonds` et `carreaux`, absence des trèfles et utilisation de `ace`.                  |
| ANO-02    | L'algorithme d'évaluation compare le joueur courant au joueur précédent plutôt qu'au meilleur candidat identifié, pouvant entraîner la désignation d'un gagnant incorrect. |
| ANO-03    | La méthode `Hand.append()` retourne un objet `ValueError` au lieu de lever une exception lorsqu'un objet invalide est fourni.                                              |
| ANO-04    | L'absence de contrôle du nombre minimal de joueurs peut entraîner une exception `IndexError` lors de l'évaluation.                                                         |

Ces limites sont volontairement conservées afin de préserver l'implémentation pédagogique du cours et de documenter les résultats de l'analyse du code.

## Technologies et outils

- Python 3
- Environnements virtuels Python (`venv`)
- PEP 8
- Flake8 (linter Python)
- Black (formateur de code Python)
- Architecture MVC
- Design patterns (Décorateur, Stratégie, Façade)
- Principes SOLID
- Injection de dépendances
- Visual Studio Code
- Git et GitHub

## Contexte

Ce repository fait partie de mon parcours de formation continue en développement web et de découverte de l'écosystème Python.

Le projet repose sur les fichiers d'exercices fournis par OpenClassrooms, dont l'historique Git d'origine a été conservé.

Le projet complémentaire de jeu de cartes est intégré directement dans ce repository, à partir d'une version pédagogique du dépôt source, sans créer de dépôt Git imbriqué.

Ce repository retrace ma progression tout au long des cinq parties du cours, à travers des notes, des exercices, des implémentations personnelles, des refactorisations et des tests fonctionnels.

## Sources

- [Cours OpenClassrooms — Écrivez du code Python maintenable](https://openclassrooms.com/fr/courses/7160741-ecrivez-du-code-python-maintenable)
- [Repository d'origine — OpenClassrooms Student Center](https://github.com/OpenClassrooms-Student-Center/ecrivez-du-code-python-maintenable)
- [Projet complémentaire — Jeu de cartes](https://github.com/OpenClassrooms-Student-Center/ecrivez-du-code-python-maintenable-jeu-de-carte)
