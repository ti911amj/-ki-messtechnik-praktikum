# -*- coding: utf-8 -*-
"""
Created on Sun Apr 27 18:21:35 2025

@author: tiemo und jakob
"""

import cv2
import numpy as np
import os
import matplotlib.pyplot as plt

# --- Pfade und Parameter ---
anzahl_bilder = 10

ordnerpfad_eingang = r"C:\HTWG_Module\KI\Praktikum\Versuch 2"  # Da wo die Weißbilder liegen
dunkelbild_pfad = r"C:\HTWG_Module\KI\Praktikum\Versuch 2\dunkelbild.png"
speicherort_weissbild = r"C:\HTWG_Module\KI\Praktikum\Versuch 2\weissbild.png"

# Liste für alle geladenen Weißbilder
bilder = []

# --- Dunkelbild laden ---
dunkelbild = cv2.imread(dunkelbild_pfad, cv2.IMREAD_GRAYSCALE)
if dunkelbild is None:
    raise FileNotFoundError(f"Dunkelbild nicht gefunden: {dunkelbild_pfad}")
dunkelbild = dunkelbild.astype(np.float64)

# --- Weißbilder laden ---
for bild_nummer in range(anzahl_bilder):
    dateiname = f"Weiss_{bild_nummer}.png"  # <<< Richtiger Dateiname!
    pfad = os.path.join(ordnerpfad_eingang, dateiname)

    bild = cv2.imread(pfad)
    if bild is None:
        print(f"Fehler: Datei {pfad} nicht gefunden.")
        continue

    graubild = cv2.cvtColor(bild, cv2.COLOR_BGR2GRAY)
    graubild = graubild.astype(np.float64)  # in double umwandeln
    bilder.append(graubild)
    
# Stacken der Bilder zu einem 3D-Array und Mittelwert pixelweise bilden
bilder_stack = np.stack(bilder, axis=0)  # (anzahl_bilder, höhe, breite)
mittelwert_weissbild = np.mean(bilder_stack, axis=0)

# Dunkelbild abziehen
korrigiertes_weissbild = mittelwert_weissbild - dunkelbild

# Normieren des Weißbildes
mittelwert = np.mean(korrigiertes_weissbild)
normiertes_weissbild = korrigiertes_weissbild / mittelwert

# --- Weißbild abspeichern (optional für spätere Korrektur) ---
np.save("normiertes_weissbild.npy", normiertes_weissbild)  # speichert als NumPy-Datei
# Wenn du lieber ein sichtbares PNG möchtest:
weissbild_anzeige = np.clip(normiertes_weissbild * 255, 0, 255).astype(np.uint8)
cv2.imwrite(speicherort_weissbild, weissbild_anzeige)

# --- Weißbild anzeigen ---
plt.imshow(normiertes_weissbild, cmap='gray')
plt.title("Normiertes Weißbild (Flatfield)")
plt.axis('off')
plt.colorbar()
plt.show()

print("Weißbild (Flatfield) erfolgreich erstellt und gespeichert.")