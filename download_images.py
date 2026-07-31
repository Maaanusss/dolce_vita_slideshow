"""
Télécharge environ une centaine d'images sur le thème "Dolce Vita"
depuis Pexels et les enregistre dans le dossier images/.

A lancer une seule fois, avant la fête (nécessite une connexion internet
et une clé API Pexels gratuite dans config.py).
"""

import glob
import os
import re

import requests

from config import PEXELS_API_KEY

IMAGES_DIR = "images"
IDS_FICHIER = f"{IMAGES_DIR}/ids_telecharges.txt"
IMAGES_PAR_MOT_CLE = 50
TOTAL_IMAGES_VISE = 1000

MOTS_CLES = [
    "dolce vita",
    "vintage italy",
    "1960s convertible car",
    "italian riviera",
    "vespa scooter",
    "capri italy",
    "amalfi coast",
    "italian summer",
]


def rechercher_photos(mot_cle, page):
    reponse = requests.get(
        "https://api.pexels.com/v1/search",
        headers={"Authorization": PEXELS_API_KEY},
        params={
            "query": mot_cle,
            "per_page": IMAGES_PAR_MOT_CLE,
            "page": page,
            "orientation": "landscape",
        },
    )
    reponse.raise_for_status()
    return reponse.json()["photos"]


def telecharger_image(url, chemin_fichier):
    reponse = requests.get(url)
    reponse.raise_for_status()
    with open(chemin_fichier, "wb") as fichier:
        fichier.write(reponse.content)


def charger_ids_deja_telecharges():
    if not os.path.exists(IDS_FICHIER):
        return set()
    with open(IDS_FICHIER) as fichier:
        return {int(ligne.strip()) for ligne in fichier if ligne.strip()}


def enregistrer_id_telecharge(photo_id):
    with open(IDS_FICHIER, "a") as fichier:
        fichier.write(f"{photo_id}\n")


def prochain_numero_fichier():
    numeros = [
        int(correspondance.group(1))
        for chemin in glob.glob(f"{IMAGES_DIR}/*.jpg")
        if (correspondance := re.search(r"(\d+)\.jpg$", chemin))
    ]
    return max(numeros, default=0) + 1


def main():
    images_existantes = len(glob.glob(f"{IMAGES_DIR}/*.jpg"))
    images_a_telecharger = TOTAL_IMAGES_VISE - images_existantes
    if images_a_telecharger <= 0:
        print(f"Déjà {images_existantes} images dans {IMAGES_DIR}/, rien à faire.")
        return

    # Les ID Pexels déjà téléchargés sont gardés même si l'image a été supprimée
    # depuis, pour ne jamais retélécharger deux fois la même photo.
    photos_deja_vues = charger_ids_deja_telecharges()
    compteur_fichier = prochain_numero_fichier()
    compteur_telecharge = 0
    page_par_mot_cle = {mot_cle: 1 for mot_cle in MOTS_CLES}
    mots_cles_epuises = set()

    while compteur_telecharge < images_a_telecharger and len(mots_cles_epuises) < len(MOTS_CLES):
        for mot_cle in MOTS_CLES:
            if compteur_telecharge >= images_a_telecharger:
                break
            if mot_cle in mots_cles_epuises:
                continue

            page = page_par_mot_cle[mot_cle]
            print(f"Recherche : {mot_cle} (page {page})")
            photos = rechercher_photos(mot_cle, page)

            if not photos:
                mots_cles_epuises.add(mot_cle)
                continue
            page_par_mot_cle[mot_cle] += 1

            for photo in photos:
                if photo["id"] in photos_deja_vues:
                    continue
                photos_deja_vues.add(photo["id"])
                enregistrer_id_telecharge(photo["id"])

                nom_fichier = f"{IMAGES_DIR}/{compteur_fichier:03d}.jpg"
                telecharger_image(photo["src"]["large"], nom_fichier)
                print(f"  -> {nom_fichier}")
                compteur_fichier += 1
                compteur_telecharge += 1

                if compteur_telecharge >= images_a_telecharger:
                    break

    total = images_existantes + compteur_telecharge
    print(f"\nTerminé : {compteur_telecharge} nouvelles images ({total} au total dans {IMAGES_DIR}/)")


if __name__ == "__main__":
    main()
