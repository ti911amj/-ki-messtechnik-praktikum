# -*- coding: utf-8 -*-
"""
Created on Sun Apr 27 18:34:07 2025

@author: tiemor und jakob
"""

import cv2
import numpy as np
import os

# --- Pfade und Parameter ---
ordnerpfad_eingang = r"C:\HTWG_Module\KI\Praktikum\Versuch 2"  # Grauwertbilder
ordnerpfad_ausgang = r"C:\HTWG_Module\KI\Praktikum\Versuch 2\VollKorrigierte_Bilder"  # Ausgangsordner
dunkelbild_pfad = r"C:\HTWG_Module\KI\Praktikum\Versuch 2\dunkelbild.png"
flatfield_pfad = r"normiertes_weissbild.npy"  # Das gespeicherte normierte Weißbild

anzahl_bilder = 10  # 10 Grauwertbilder

# Ausgangsordner erstellen, falls nicht vorhanden
if not os.path.exists(ordnerpfad_ausgang):
    os.makedirs(ordnerpfad_ausgang)

# --- Dunkelbild laden ---
dunkelbild = cv2.imread(dunkelbild_pfad, cv2.IMREAD_GRAYSCALE)
if dunkelbild is None:
    raise FileNotFoundError(f"Dunkelbild nicht gefunden: {dunkelbild_pfad}")
dunkelbild = dunkelbild.astype(np.float64)

# --- Flatfield (normiertes Weißbild) laden ---
flatfield = np.load(flatfield_pfad)
if flatfield is None:
    raise FileNotFoundError(f"Flatfield nicht gefunden: {flatfield_pfad}")

# --- Alle Grauwertbilder voll korrigieren ---
for bild_nummer in range(anzahl_bilder):
    eingabebild_name = f"Grauwerte_{bild_nummer} - Kopie.png"  # Deine Grauwertbilder
    eingabebild_pfad = os.path.join(ordnerpfad_eingang, eingabebild_name)

    eingabebild = cv2.imread(eingabebild_pfad, cv2.IMREAD_GRAYSCALE)
    if eingabebild is None:
        print(f"Fehler: Datei {eingabebild_pfad} nicht gefunden.")
        continue

    eingabebild = eingabebild.astype(np.float64)

    # --- Kalibrierung ---
    # 1. Dunkelbild abziehen
    dunkelkorrektur = eingabebild - dunkelbild

    # 2. Durch Flatfield teilen
    vollkorrigiertes_bild = dunkelkorrektur / flatfield

    # 3. Werte auf 0-255 begrenzen
    vollkorrigiertes_bild = np.clip(vollkorrigiertes_bild, 0, 255).astype(np.uint8)

    # 4. Speichern
    ausgabename = f"vollkorrigiert_Grauwerte_{bild_nummer}.png"
    ausgabepfad = os.path.join(ordnerpfad_ausgang, ausgabename)
    cv2.imwrite(ausgabepfad, vollkorrigiertes_bild)

    print(f"Vollständig korrigiertes Bild gespeichert: {ausgabepfad}")

print("\n✅ Alle Bilder wurden erfolgreich komplett kalibriert!")