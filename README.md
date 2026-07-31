# Diaporama Dolce Vita

Diaporama plein écran pour la fête, qui change d'image toutes les 20 secondes.

## Installation (une fois)

```bash
pip install -r requirements.txt
```

## 1. Récupérer les images (à faire avant la fête, avec internet)

1. Crée un compte gratuit sur https://www.pexels.com/api/ et récupère ta clé API.
2. Copie `config.example.py` en `config.py` et colle ta clé dedans (`config.py` n'est pas versionné dans git).
3. Lance :

```bash
python download_images.py
```

Environ 1000 images seront téléchargées dans le dossier `images/`.
Tu peux ouvrir ce dossier et supprimer les images qui ne te plaisent pas,
ou en ajouter d'autres toi-même (formats `.jpg` ou `.png`).

Le script peut être relancé sans risque : il ne retélécharge jamais une photo
déjà récupérée (suivi dans `images/ids_telecharges.txt`) et complète juste
ce qu'il manque pour atteindre la cible.

## 2. Lancer le diaporama (le jour J, plus besoin d'internet)

```bash
python slideshow.py
```

- Plein écran automatique, images agrandies au maximum sans déformation.
- La couleur des bandes autour de l'image s'adapte à la couleur dominante de la photo.
- Ordre aléatoire (toutes les images passent avant qu'une ne se répète).
- Change d'image toutes les 20 secondes.
- Touche **Echap** pour quitter.
