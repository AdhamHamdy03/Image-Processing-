import cv2
import matplotlib.pyplot as plt
import numpy as np




#PARTIE1

# charger l'image (chemin complet ou juste le nom si dans le même dossier)
img = cv2.imread("MonaLisa.jpg")

# convertir en RGB (car cv2 charge en BGR)
img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

# fonction pour garder que la composante rouge
def extraire_rouge(image):
    copie = image.copy()       # on fait une copie pour ne pas modifier l'original
    copie[:, :, 1] = 0         # on met la couche verte à 0
    copie[:, :, 2] = 0         # on met la couche bleue à 0
    return copie

# appliquer la fonction
rouge = extraire_rouge(img)

# afficher l’image originale et l’image rouge
plt.subplot(1,2,1)
plt.imshow(img)
plt.title("Original")

plt.subplot(1,2,2)
plt.imshow(rouge)
plt.title("Composante Rouge")
plt.show()


#PARTIE2
# fonction pour faire le négatif d’une image
def negatif(image):
    return 255 - image   # on fait 255 - valeur de chaque pixel

# appliquer la fonction
neg = negatif(img)

# afficher
plt.subplot(1,2,1)
plt.imshow(img)
plt.title("Original")

plt.subplot(1,2,2)
plt.imshow(neg)
plt.title("Négatif")
plt.show()


#PARTIE3
# fonction pour convertir une image couleur en niveaux de gris
def en_gris(image):
    # on calcule la formule pour chaque pixel
    gris = 0.299 * image[:, :, 0] + 0.587 * image[:, :, 1] + 0.114 * image[:, :, 2]
    gris = gris.astype("uint8")   # on remet en entier (0-255)
    
    # on répète la même valeur sur les 3 canaux pour afficher en RGB
    return cv2.merge([gris, gris, gris])

# appliquer la fonction
img_gris = en_gris(img)

# afficher
plt.subplot(1,2,1)
plt.imshow(img)
plt.title("Original")

plt.subplot(1,2,2)
plt.imshow(img_gris, cmap="gray")
plt.title("Niveaux de gris")
plt.show()


#PARTIE4
# fonction pour appliquer un filtre sépia
def en_sepia(image):
    # on convertit en float pour éviter les débordements
    sepia = image.astype(float)

    # formules pour chaque canal
    tr = 0.393 * sepia[:, :, 0] + 0.769 * sepia[:, :, 1] + 0.189 * sepia[:, :, 2]
    tg = 0.349 * sepia[:, :, 0] + 0.686 * sepia[:, :, 1] + 0.168 * sepia[:, :, 2]
    tb = 0.272 * sepia[:, :, 0] + 0.534 * sepia[:, :, 1] + 0.131 * sepia[:, :, 2]

    # on limite les valeurs à 255 max
    tr = np.clip(tr, 0, 255)
    tg = np.clip(tg, 0, 255)
    tb = np.clip(tb, 0, 255)

    # on reforme une image RGB
    sepia_img = np.zeros_like(image)
    sepia_img[:, :, 0] = tr
    sepia_img[:, :, 1] = tg
    sepia_img[:, :, 2] = tb

    return sepia_img.astype("uint8")

# appliquer la fonction
img_sepia = en_sepia(img)

# afficher
plt.subplot(1,2,1)
plt.imshow(img)
plt.title("Original")

plt.subplot(1,2,2)
plt.imshow(img_sepia)
plt.title("Sépia")
plt.show()



#PARTIE5
# fonction pour augmenter le contraste
def contraste(image):
    # on copie l'image pour travailler dessus
    img_contraste = image.copy().astype(float)
    
    # appliquer les règles
    img_contraste[img_contraste < 30] = 0
    img_contraste[img_contraste > 225] = 255
    
    # pour les valeurs entre 30 et 225
    masque = (img_contraste >= 30) & (img_contraste <= 225)
    img_contraste[masque] = (255.0 / 195.0) * (img_contraste[masque] - 30) + 0.5
    
    return img_contraste.astype("uint8")

# appliquer la fonction
img_contraste = contraste(img)

# afficher
plt.subplot(1,2,1)
plt.imshow(img)
plt.title("Original")

plt.subplot(1,2,2)
plt.imshow(img_contraste)
plt.title("Contraste")
plt.show()

#PARTIE6
import numpy as np
import matplotlib.pyplot as plt
import cv2

# 1) Je converti  en niveaux de gris 
def en_gris(image):
    gris = 0.299*image[:, :, 0] + 0.587*image[:, :, 1] + 0.114*image[:, :, 2]
    return gris.astype("uint8")

gris = en_gris(img)  

# 2) seuillage Otsu (choisit T automatiquement)
# cv2.threshold attend une image 8 bits en niveaux de gris
T, binaire_otsu = cv2.threshold(gris, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

print("Seuil trouvé par Otsu =", T)

# 3) afficher histogramme + ligne du seuil
plt.figure(figsize=(10,4))
plt.subplot(1,2,1)
plt.imshow(gris, cmap="gray")
plt.title("Gris")

plt.subplot(1,2,2)
plt.hist(gris.ravel(), bins=256)     # histogramme des intensités
plt.axvline(T, linestyle="--")       # on trace le seuil Otsu
plt.title("Histogramme (avec seuil Otsu)")
plt.tight_layout()
plt.show()

# --- 4) afficher la binaire Otsu
plt.imshow(binaire_otsu, cmap="gray")
plt.title("Binaire (Otsu)")
plt.show()

#Otsu choisit T qui sépare au mieux deux « bosses » de l’histogramme (fond/objet). 
# Si l’histogramme est bien bimodal, le T auto est proche du « creux » entre les deux.


# seuillage simple avec un T choisi à la main
T_fix = 130
binaire_fix = np.where(gris >= T_fix, 255, 0).astype("uint8")

plt.imshow(binaire_fix, cmap="gray")
plt.title(f"Binaire (T = {T_fix})")
plt.show()

#Ici je force T=130 pour comparer. Quand l’image est sombre ou très claire, il faut ajuster T.

# Avec l'image en couleur, je choisi un seuil 
T_color = 120

# on copie l'image couleur
quant3 = img.copy().astype("uint8")

# seuil par canal
R = np.where(quant3[:, :, 0] >= T_color, 255, 0).astype("uint8")
G = np.where(quant3[:, :, 1] >= T_color, 255, 0).astype("uint8")
B = np.where(quant3[:, :, 2] >= T_color, 255, 0).astype("uint8")

# recomposer l'image 3 canaux
quant3 = cv2.merge([R, G, B])

plt.imshow(quant3)
plt.title(f"8 couleurs (T = {T_color})")
plt.show()


#PARTIE7

# fonction qui retourne l'image autour de l'axe horizontal (haut <-> bas)
def flip_horizontal(image):
    # on inverse l'ordre des lignes
    return image[::-1, :, :]   

# appliquer
img_flip = flip_horizontal(img)

# afficher
plt.subplot(1,2,1)
plt.imshow(img)
plt.title("Original")

plt.subplot(1,2,2)
plt.imshow(img_flip)
plt.title("Flip (axe horizontal)")
plt.show()


#PARTIE8
# fonction pour ajouter un bord bleu de 5 px
def bord_bleu(image, epaisseur=5):
    copie = image.copy()
    
    # haut et bas
    copie[:epaisseur, :, :] = [0, 0, 255]
    copie[-epaisseur:, :, :] = [0, 0, 255]
    
    # gauche et droite
    copie[:, :epaisseur, :] = [0, 0, 255]
    copie[:, -epaisseur:, :] = [0, 0, 255]
    
    return copie

# appliquer
img_bord = bord_bleu(img, 5)

# afficher
plt.subplot(1,2,1)
plt.imshow(img)
plt.title("Original")

plt.subplot(1,2,2)
plt.imshow(img_bord)
plt.title("Bord bleu (5 pixel)")
plt.show()


#PARTIE9
import numpy as np

# fonction pour ajouter un effet relief

   
def relief(image, epaisseur=10):
    copie = image.copy().astype(int)

    h, w, _ = copie.shape

    # haut (éclaircir)
    copie[:epaisseur, epaisseur:w-epaisseur, :] += 65

    # bas (assombrir)
    copie[h-epaisseur:, epaisseur:w-epaisseur, :] -= 65

    # gauche (assombrir)
    copie[epaisseur:h-epaisseur, :epaisseur, :] -= 40

    # droite (assombrir)
    copie[epaisseur:h-epaisseur, w-epaisseur:, :] -= 40

    # coins → on peut garder la logique du haut/bas
    # coin haut-gauche
    copie[:epaisseur, :epaisseur, :] += 65
    # coin haut-droit
    copie[:epaisseur, w-epaisseur:, :] += 65
    # coin bas-gauche
    copie[h-epaisseur:, :epaisseur, :] -= 65
    # coin bas-droit
    copie[h-epaisseur:, w-epaisseur:, :] -= 65

    # clip (0-255)
    copie = np.clip(copie, 0, 255)

    return copie.astype("uint8")

#appliquer 
img_relief = relief(img, 10)

# afficher
plt.subplot(1,2,1)
plt.imshow(img)
plt.title("Original")

plt.subplot(1,2,2)
plt.imshow(img_relief)
plt.title("Relief (avec coins)")
plt.show()


#PARTIE10


# fonction pour pixeliser une image
def pixeliser(image, taille=10):
    img = image.copy()
    h, w, c = img.shape

    # on parcourt l'image par pas de "taille"
    for y in range(0, h, taille):
        for x in range(0, w, taille):
            # bloc courant 
            bloc = img[y:y+taille, x:x+taille]

            # moyenne par canal (R,G,B)
            r = int(bloc[:, :, 0].mean())
            g = int(bloc[:, :, 1].mean())
            b = int(bloc[:, :, 2].mean())

            # on remplace tout le bloc par la moyenne
            img[y:y+taille, x:x+taille] = [r, g, b]
    return img

# appliquer et afficher
img_pix = pixeliser(img, 10)

plt.subplot(1,2,1); plt.imshow(img);     plt.title("Original")
plt.subplot(1,2,2); plt.imshow(img_pix); plt.title("Pixelisé (10×10)")
plt.show()


#PARTIE11
#L’image est trop sombre → j’étire le contraste.
#J’utilise CLAHE pour améliorer localement les détails.
#Un léger renforcement de netteté rend les bords plus visibles.

import cv2
import numpy as np
import matplotlib.pyplot as plt

# charger l'image
img_color = cv2.imread("aquitain.tif", cv2.IMREAD_GRAYSCALE)  # en gris directement
print("Shape:", img_color.shape, "dtype:", img_color.dtype)

# étirement de contraste
mn, mx = np.min(img_color), np.max(img_color)
etire = ((img_color - mn) * (255.0 / (mx - mn))).clip(0,255).astype(np.uint8)

# CLAHE (égalisation locale)
clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))
clahe_img = clahe.apply(etire)

# netteté légère
flou = cv2.GaussianBlur(clahe_img, (0,0), 1.0)
net = cv2.addWeighted(clahe_img, 1.5, flou, -0.5, 0)

# afficher
plt.figure(figsize=(12,6))
plt.subplot(1,3,1); plt.imshow(img_color, cmap="gray"); plt.title("Original (très sombre)"); plt.axis("off")
plt.subplot(1,3,2); plt.imshow(etire, cmap="gray"); plt.title("Contraste étiré"); plt.axis("off")
plt.subplot(1,3,3); plt.imshow(net, cmap="gray"); plt.title("Améliorée (CLAHE + netteté)"); plt.axis("off")
plt.show()


#PARTIE12
#a) LISSAGE 3×3 (passe-bas)  -> moyenne des 9 pixels

def lissage_3x3(image_rgb):
    # noyau 3x3 avec 1/9 partout (moyenne)
    kernel = np.ones((3,3), np.float32) / 9.0
    # je passe en float pour éviter des soucis de saturation pendant le calcul
    imf = image_rgb.astype(np.float32)
    flou = cv2.filter2D(imf, -1, kernel)      # convolution
    flou = np.clip(flou, 0, 255).astype(np.uint8)
    return flou

img_lisse = lissage_3x3(img)

plt.figure(figsize=(10,4))
plt.subplot(1,2,1); plt.imshow(img);       plt.title("Original"); plt.axis("off")
plt.subplot(1,2,2); plt.imshow(img_lisse); plt.title("Lissage 3x3"); plt.axis("off")
plt.show()


# 12.b) ACCENTUATION (passe-haut) -> rend l’image plus nette
#      noyau demandé dans l’énoncé
def accentuation(image_rgb):
    kernel = np.array([[ 0,  -0.5,  0],
                       [-0.5,  3.0, -0.5],
                       [ 0,  -0.5,  0]], dtype=np.float32)
    imf = image_rgb.astype(np.float32)
    sharp = cv2.filter2D(imf, -1, kernel)
    sharp = np.clip(sharp, 0, 255).astype(np.uint8)  # je bloque entre 0 et 255
    return sharp

img_accent = accentuation(img)

plt.figure(figsize=(10,4))
plt.subplot(1,2,1); plt.imshow(img);        plt.title("Original"); plt.axis("off")
plt.subplot(1,2,2); plt.imshow(img_accent); plt.title("Accentuation (passe-haut)"); plt.axis("off")
plt.show()


# 12.c) GRADIENT / SOBEL -> détection de bords
#     on travaille sur l’intensité (image en niveaux de gris)
#     noyaux Sobel (x et y) de l’énoncé
def sobel_edges(image_rgb):
    g = en_gris(image_rgb).astype(np.float32)

    # noyaux Sobel 3×3
    kx = np.array([[-1, 0, 1],
                   [-2, 0, 2],
                   [-1, 0, 1]], dtype=np.float32)
    ky = np.array([[-1, -2, -1],
                   [ 0,  0,  0],
                   [ 1,  2,  1]], dtype=np.float32)

    gx = cv2.filter2D(g, cv2.CV_32F, kx)   # gradient horizontal
    gy = cv2.filter2D(g, cv2.CV_32F, ky)   # gradient vertical

    # magnitude du gradient = force du bord
    mag = np.sqrt(gx*gx + gy*gy)

    # je normalise sur 0..255 pour afficher proprement
    mag = (255 * (mag / (mag.max() + 1e-8))).astype(np.uint8)
    return mag

img_sobel = sobel_edges(img)

plt.figure(figsize=(10,4))
plt.subplot(1,2,1); plt.imshow(en_gris(img), cmap="gray"); plt.title("Gris (intensité)"); plt.axis("off")
plt.subplot(1,2,2); plt.imshow(img_sobel,   cmap="gray");  plt.title("Sobel (bords)");   plt.axis("off")
plt.show()

#a) le lissage moyenne les voisins → image plus floue (bruit réduit).
#b) l’accentuation renforce les détails (attention aux saturations, je clippe 0–255).
#c) Sobel calcule le gradient (gx, gy) sur l’intensité, puis la magnitude → met en évidence les bords.