# -*- coding: utf-8 -*-
"""
Created on Sun Apr 27 18:01:42 2025

@author: tiemor und jakob
"""

import cv2
import numpy as np
import os

# --- Pfade und Parameter ---
ordnerpfad_eingang = r"C:\HTWG_Module\KI\Praktikum\Versuch 2"    # Pfad zu den Originalbildern
dunkelbild_pfad = r"C:\HTWG_Module\KI\Praktikum\Versuch 2\dunkelbild.png"  # Dunkelbild
ordnerpfad_ausgang = r"C:\HTWG_Module\KI\Praktikum\Versuch 2\Korrigierte_Bilder"  # Ausgangsordner

anzahl_bilder = 10  # 10 Grauwertbilder

# Ausgangsordner erstellen, falls nicht vorhanden
if not os.path.exists(ordnerpfad_ausgang):
    os.makedirs(ordnerpfad_ausgang)

# --- Dunkelbild laden ---
dunkelbild = cv2.imread(dunkelbild_pfad, cv2.IMREAD_GRAYSCALE)
if dunkelbild is None:
    raise FileNotFoundError(f"Dunkelbild nicht gefunden: {dunkelbild_pfad}")
dunkelbild = dunkelbild.astype(np.float64)

# --- Alle Grauwertbilder korrigieren ---
for bild_nummer in range(anzahl_bilder):
    eingabebild_name = f"Grauwerte_{bild_nummer} - Kopie.png"  # Achtung! Deine Grauwert-Dateien heißen "Grauwerte_..."
    eingabebild_pfad = os.path.join(ordnerpfad_eingang, eingabebild_name)

    eingabebild = cv2.imread(eingabebild_pfad, cv2.IMREAD_GRAYSCALE)
    if eingabebild is None:
        print(f"Fehler: Datei {eingabebild_pfad} nicht gefunden.")
        continue

    eingabebild = eingabebild.astype(np.float64)

    # Dunkelbild abziehen
    korrigiertes_bild = eingabebild - dunkelbild

    # Werte auf gültigen Bereich beschränken
    korrigiertes_bild = np.clip(korrigiertes_bild, 0, 255).astype(np.uint8)

    # Speichern
    ausgabename = f"korrigiert_Grauwerte_{bild_nummer}.png"
    ausgabepfad = os.path.join(ordnerpfad_ausgang, ausgabename)
    cv2.imwrite(ausgabepfad, korrigiertes_bild)

    print(f"Korrigiertes Bild gespeichert: {ausgabepfad}")

print("\nAlle Grauwertbilder wurden erfolgreich korrigiert!")

