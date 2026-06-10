# -*- coding: utf-8 -*-
"""
Created on Sun Apr 27 15:39:30 2025

@author: tiemor und jakob
"""

import cv2
import numpy as np
import pandas as pd
import os

# --- Parameter ---
anzahl_bilder = 10
anzahl_stufen = 5

# Dein Ordnerpfad (bitte Pfad anpassen, falls nötig)
ordnerpfad = r"C:\HTWG_Module\KI\Praktikum\Versuch 2"

# Listen zum Speichern der Mittelwerte und Standardabweichungen aller Bilder
alle_mittelwerte = []
alle_standardabweichungen = []

for bild_nummer in range(anzahl_bilder):
    # Dateinamen zusammenbauen
    dateiname = f"Grauwerte_{bild_nummer} - Kopie.png"  # Dateiendung ggf. anpassen
    pfad = os.path.join(ordnerpfad, dateiname)
    
    # Bild einlesen und in Grauwert umwandeln
    bild = cv2.imread(pfad)
    if bild is None:
        print(f"Fehler: Datei {pfad} nicht gefunden.")
        continue
    graubild = cv2.cvtColor(bild, cv2.COLOR_BGR2GRAY)

    # Bildgröße bestimmen
    hoehe, breite = graubild.shape
    breite_stufe = breite // anzahl_stufen

    mittelwerte = []
    standardabweichungen = []

    for i in range(anzahl_stufen):
        # Horizontale Bereiche auswählen
        x_start = i * breite_stufe
        x_end = (i + 1) * breite_stufe
        unterbild = graubild[:, x_start:x_end]
        
        # Optional: Ränder oben/unten abschneiden, um Randartefakte zu vermeiden
        rand = 10
        unterbild = unterbild[rand:-rand, :]  # schneidet 10 Pixel oben und unten ab

        # Mittelwert und Standardabweichung berechnen
        mittelwert = np.mean(unterbild)
        stdabw = np.std(unterbild)
        
        mittelwerte.append(mittelwert)
        standardabweichungen.append(stdabw)

    # Speichern der Werte für das aktuelle Bild
    alle_mittelwerte.append(mittelwerte)
    alle_standardabweichungen.append(standardabweichungen)

# --- Ergebnisse als große Tabelle ---
df = pd.DataFrame()

# Statt range(anzahl_bilder) => range(len(alle_mittelwerte)) !
for idx in range(len(alle_mittelwerte)):
    df_temp = pd.DataFrame({
        "Bildnummer": [idx] * anzahl_stufen,
        "Stufe": list(range(1, anzahl_stufen+1)),
        "Mittelwert": alle_mittelwerte[idx],
        "Standardabweichung": alle_standardabweichungen[idx]
    })
    df = pd.concat([df, df_temp], ignore_index=True)
    
# Ausgabe
print(df)

# Optional: Tabelle als CSV speichern
df.to_csv("auswertung_graustufen.csv", index=False)
