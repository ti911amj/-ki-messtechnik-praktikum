# -*- coding: utf-8 -*-
"""
Created on Sun Apr 27 19:42:33 2025

TODO (4) Pixelfehler
Korrigieren Sie mithilfe Ihres Programms aus Aufgabe 3 das Bild des Grauwertkeils aus Aufgabe1.
Werten Sie nun erneut das korrigierte Bild aus Aufgabe4 mit diesem Programm aus und erstellen Sie die zugehörige Tabelle. Ergibt sich eine Verbesserung?

@author: tiemo
"""

import cv2 as cv
import numpy as np
import os

# --- Funktionen ---

def mark_pixels(image_path, threshold, color):
    """Markiere Hot-Pixels oder Dead-Pixels in einem Bild."""
    image = cv.imread(image_path, cv.IMREAD_GRAYSCALE)

    if image is None:
        print(f"Fehler: Bild {image_path} konnte nicht geladen werden!")
        return

    image = image.astype(np.double)
    marked_image = cv.cvtColor(image.astype(np.uint8), cv.COLOR_GRAY2BGR)

    if color == 'red':  # Hot Pixels
        marked_image[image > threshold] = [0, 0, 255]
    elif color == 'blue':  # Dead Pixels
        marked_image[image < threshold] = [255, 0, 0]

    output_path = image_path.replace('.png', '_marked.png')
    cv.imwrite(output_path, marked_image)

def calculate_white_image(white_images_path, dark_image_path, output_path):
    """Berechne das Flatfield-White-Image."""
    imgarr = []
    for nummer in range(10):
        pfad = os.path.join(white_images_path, f"Weiss_{nummer}.png")
        img = cv.imread(pfad, cv.IMREAD_GRAYSCALE)

        if img is None:
            print(f"Fehler: Bild {pfad} konnte nicht geladen werden!")
            continue

        img = img.astype(np.double)
        imgarr.append(img)

    if len(imgarr) == 0:
        raise ValueError("Keine Weißbilder gefunden. Überprüfe die Pfade!")

    mean_image = np.mean(imgarr, axis=0)
    dark_image = cv.imread(dark_image_path, cv.IMREAD_GRAYSCALE).astype(np.double)

    white_image = mean_image - dark_image
    white_image = np.clip(white_image, 1, None)  # Vermeide Division durch 0

    # Save the White Image
    cv.imwrite(os.path.join(output_path, "white_image.png"), white_image.astype(np.uint8))

    # Show contrast-normalized White Image
    normalized_white_image = white_image / np.max(white_image)
    cv.imshow('White Image', normalized_white_image)
    cv.waitKey(0)
    cv.destroyAllWindows()

    return white_image

def correct_image(input_image_path, dark_image_path, white_image, output_path):
    """Korrigiere ein Bild mit Dunkelbild- und Weißbildkorrektur."""
    input_image = cv.imread(input_image_path, cv.IMREAD_GRAYSCALE)
    dark_image = cv.imread(dark_image_path, cv.IMREAD_GRAYSCALE)

    if input_image is None or dark_image is None:
        print("Fehler: Eingabebild oder Dunkelbild konnte nicht geladen werden!")
        return

    input_image = input_image.astype(np.double)
    dark_image = dark_image.astype(np.double)

    corrected_image = (input_image - dark_image) / white_image
    corrected_image_uint8 = np.clip(corrected_image, 0, 255).astype(np.uint8)

    output_file = os.path.join(output_path, "corrected_image.png")
    cv.imwrite(output_file, corrected_image_uint8)

    return output_file

# --- Hauptprogramm ---

# Setze Pfade
basis_pfad = r"C:\HTWG_Module\KI\Praktikum\Versuch 2"
dark_image_path = os.path.join(basis_pfad, "dunkelbild.png")
output_path = basis_pfad
graubild_path = os.path.join(basis_pfad, "Graubild.png")

# 1. White Image erstellen
white_image = calculate_white_image(
    white_images_path=basis_pfad,
    dark_image_path=dark_image_path,
    output_path=output_path
)

# 2. Grauwertbild korrigieren
corrected_image_path = correct_image(
    input_image_path=graubild_path,
    dark_image_path=dark_image_path,
    white_image=white_image,
    output_path=output_path
)

# 3. Analyse des korrigierten Bilds
if corrected_image_path:
    corrected_image = cv.imread(corrected_image_path, cv.IMREAD_GRAYSCALE)

    if corrected_image is None:
        print(f"Error: Could not read the corrected image at {corrected_image_path}")
    else:
        mean = np.mean(corrected_image)
        stddev = np.std(corrected_image)
        print(f'Corrected Image: Mean = {mean:.2f}, StdDev = {stddev:.2f}')

# 4. Hotpixel- und Deadpixel-Erkennung
mark_pixels(os.path.join(basis_pfad, "dark_image.png"), 50, 'red')
mark_pixels(os.path.join(basis_pfad, "white_image.png"), 50, 'blue')
