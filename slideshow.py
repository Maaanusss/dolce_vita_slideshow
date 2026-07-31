"""
Diaporama plein écran qui affiche les images du dossier images/
en changeant toutes les 60 secondes.

A lancer le jour de la fête, en fond pendant que la musique joue.
Touche Echap pour quitter.
"""

import glob
import random
import tkinter as tk

from PIL import Image, ImageTk

DOSSIER_IMAGES = "images"
DELAI_MS = 20_000  # 20 secondes


class Diaporama:
    def __init__(self, fenetre):
        self.fenetre = fenetre
        self.fenetre.title("Dolce Vita")
        self.fenetre.configure(background="black")
        self.fenetre.attributes("-fullscreen", True)
        self.fenetre.bind("<Escape>", lambda event: self.fenetre.destroy())

        self.label = tk.Label(self.fenetre, background="black")
        self.label.pack(expand=True, fill="both")

        self.chemins_images = glob.glob(f"{DOSSIER_IMAGES}/*.jpg") + glob.glob(f"{DOSSIER_IMAGES}/*.png")
        if not self.chemins_images:
            raise SystemExit(f"Aucune image trouvée dans {DOSSIER_IMAGES}/")
        random.shuffle(self.chemins_images)

        self.index = 0
        self.afficher_image_suivante()

    def afficher_image_suivante(self):
        chemin = self.chemins_images[self.index]
        self.afficher_image(chemin)

        self.index += 1
        if self.index >= len(self.chemins_images):
            self.index = 0
            random.shuffle(self.chemins_images)

        self.fenetre.after(DELAI_MS, self.afficher_image_suivante)

    def afficher_image(self, chemin):
        largeur_ecran = self.fenetre.winfo_screenwidth()
        hauteur_ecran = self.fenetre.winfo_screenheight()

        image = Image.open(chemin).convert("RGB")

        couleur_bande = image.resize((1, 1), Image.LANCZOS).getpixel((0, 0))
        couleur_bande_hex = "#%02x%02x%02x" % couleur_bande
        self.fenetre.configure(background=couleur_bande_hex)
        self.label.configure(background=couleur_bande_hex)

        ratio = min(largeur_ecran / image.width, hauteur_ecran / image.height)
        nouvelle_taille = (int(image.width * ratio), int(image.height * ratio))
        image = image.resize(nouvelle_taille, Image.LANCZOS)

        self.photo = ImageTk.PhotoImage(image)  # référence gardée pour éviter le garbage collection
        self.label.configure(image=self.photo)


if __name__ == "__main__":
    fenetre = tk.Tk()
    Diaporama(fenetre)
    fenetre.mainloop()
