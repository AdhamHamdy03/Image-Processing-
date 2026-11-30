#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Sep 22 10:06:02 2025

@author: adham
"""

import cv2
import matplotlib.pyplot as plt
import numpy as np




#PARTIE1

# charger l'image (chemin complet ou juste le nom si dans le même dossier)
img = cv2.imread("Lena.jpg")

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

