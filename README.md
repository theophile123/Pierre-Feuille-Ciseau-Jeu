# Pierre-Feuille-Ciseaux (OpenCV & MediaPipe)

Application interactive de Pierre-Feuille-Ciseaux en temps réel contrôlée par la main via une webcam. Le projet a été conçu en Python avec **OpenCV** pour la capture vidéo et **MediaPipe Tasks** pour la détection des points de repère de la main.

Ce projet fait partie du projet [Main articulée](https://github.com/theophile123/Main-Robot). Les deux projets ont pour objectif de jouer à pierre-feuille-ciseau en faisant bouger la main articulée pour former une pierre, un ciseaux ou une feuille.



https://github.com/user-attachments/assets/8967776e-4f0b-4dd5-b69f-923a0e8dce5d


## Fonctionnalités

- Flux vidéo webcam en temps réel avec effet miroir.
- Détection des 21 points de repère (*landmarks*) d'une main via `hand_landmarker.task`.
- Affichage des points rouges sur le bout des 5 doigts et du nombre de doigts levés.
- Reconnaissance des gestes : **Pierre**, **Feuille**, **Ciseau** ou **Illisible**.
- Boucle de jeu non bloquante avec machine à états : attente, décompte de 3 secondes, tirage aléatoire de l'ordinateur et affichage du résultat.
- 'ESPACE' pour jouet & 'q' pour quitter (il faut être sur la fenêtre webcam)

*Pierre*

<img width="25%" height="1600" alt="WhatsApp Image 2026-12-20 at 22 34 32 (1)" src="https://github.com/user-attachments/assets/fcbf6770-1b61-4a39-8644-6ecef3911b6a" />

*Feuille*

<img width="25%" height="1600" alt="WhatsApp Image 2026-12-20 at 22 34 32 (3)" src="https://github.com/user-attachments/assets/f6d0fc89-e18c-43e7-b221-7a5efe42438b" />

*Ciseau*

<img width="25%" height="1600" alt="WhatsApp Image 2026-12-20 at 22 34 32 (2)" src="https://github.com/user-attachments/assets/1378289d-7688-4fe3-8590-571bc5cb2c90" />

*Illisible*

<img width="25%" height="1600" alt="WhatsApp Image 2026-12-20 at 22 34 32" src="https://github.com/user-attachments/assets/f7abb433-4456-4618-b467-c567e511cbf6" />


## Prérequis et installation

1. Cloner le dépôt et créer un environnement virtuel :
   ```bash
   git clone <url-du-depot>
   cd <nom-du-dossier>
   python3 -m venv .venv
   source .venv/bin/activate

## Structure du projet
```text
.
├── main.py                # Script principal
├── hand_landmarker.task   # Modèle MediaPipe
├── .gitignore
└── README.md
