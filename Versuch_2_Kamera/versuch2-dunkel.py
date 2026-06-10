# -*- coding: utf-8 -*-
"""
Created on Sun Apr 27 15:39:30 2025

@author: tiemor und jakob
"""

import cv2
import numpy as np
import os
import matplotlib.pyplot as plt

# --- Parameter ---
anzahl_bilder = 10

# Ordnerpfad zu deinen Dunkelbildern
ordnerpfad = r"C:\HTWG_Module\KI\Praktikum\Versuch 2"

# Liste für alle geladenen Bilder
bilder = []

for bild_nummer in range(anzahl_bilder):
    # <-- Richtiger Dateiname!
    dateiname = f"Dunkel_{bild_nummer} - Kopie.png"
    pfad = os.path.join(ordnerpfad, dateiname)

    bild = cv2.imread(pfad)
    if bild is None:
        print(f"Fehler: Datei {pfad} nicht gefunden.")
        continue

    graubild = cv2.cvtColor(bild, cv2.COLOR_BGR2GRAY)
    graubild = graubild.astype(np.float64)  # in double umwandeln
    bilder.append(graubild)

# Stacken der Bilder zu einem 3D-Array und Mittelwert pixelweise bilden
bilder_stack = np.stack(bilder, axis=0)  # Shape: (anzahl_bilder, höhe, breite)
dunkelbild = np.mean(bilder_stack, axis=0)  # Pixelweiser Mittelwert

# --- Dunkelbild speichern (optional) ---
cv2.imwrite("dunkelbild.png", np.clip(dunkelbild, 0, 255).astype(np.uint8))

# --- Dunkelbild kontrastmaximiert anzeigen ---
# Normieren fürs Anzeigen
dunkelbild_normiert = cv2.normalize(dunkelbild, None, alpha=0, beta=255, norm_type=cv2.NORM_MINMAX)
dunkelbild_normiert = np.clip(dunkelbild_normiert, 0, 255).astype(np.uint8)

plt.imshow(dunkelbild_normiert, cmap='gray')
plt.title("Kontrastmaximiertes Dunkelbild")
plt.axis('off')
plt.show()


