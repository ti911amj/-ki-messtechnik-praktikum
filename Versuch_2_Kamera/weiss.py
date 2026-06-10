# -*- coding: utf-8 -*-
"""
Created on Sun Apr 27 19:28:33 2025

TODO (3) 
Schreiben Sie eine Routine, die die 10 Bilder einliest und ihren Mittelwert berechnet. Subtrahieren Sie von dem Mittelwertbild das Dunkelbild und speichern Sie das resultierende Weissbild ab. Stellen Sie das Weissbild kontrastmaximiert dar.
Erweitern Sie die Routine zur Subtraktion des Dunkelbildes aus Aufgabe 2 so, dass das Weissbild eingelesen, in double umgewandelt wird und so normiert wird, dass sein Mittelwert 1 ist. Das durch Abzug des Dunkelbildes korrigierte Eingangsbild wird anschliessend durch das normierte Weissbild dividiert.

@author: tiemo
"""

import cv2 as cv
import numpy as np

def calculate_white_image(white_images_path, dark_image_path, output_path):
    imgarr = []
    for nummer in range(10):
        pfad = f"{white_images_path}\\Weiss_{nummer}.png"  # <<< Hier jetzt richtig!
        img = cv.imread(pfad, cv.IMREAD_GRAYSCALE)

        if img is None:
            print(f"Fehler: Bild {pfad} konnte nicht geladen werden.")
            continue

        img = img.astype(np.double)
        imgarr.append(img)

    if len(imgarr) == 0:
        raise ValueError("Keine Weißbilder gefunden. Überprüfe die Pfade!")

    mean_image = np.mean(imgarr, axis=0)

    dark_image = cv.imread(dark_image_path, cv.IMREAD_GRAYSCALE).astype(np.double)

    # Calculate white image
    white_image = mean_image - dark_image
    cv.imwrite(f"{output_path}\\white_image.png", white_image.astype(np.uint8))

    # contrast maximized
    normalized_white_image = white_image / np.max(white_image)
    cv.imshow('White Image', normalized_white_image)
    cv.waitKey(0)
    cv.destroyAllWindows()
    return white_image

# correct an input image by subtracting the dark image and dividing by the white image
def correct_image(input_image_path, dark_image_path, white_image, output_path):
    
    input_image = cv.imread(input_image_path, cv.IMREAD_GRAYSCALE).astype(np.double)
    dark_image = cv.imread(dark_image_path, cv.IMREAD_GRAYSCALE).astype(np.double)

    corrected_image = (input_image - dark_image) / white_image

    # Clip to [0, 255] and convert to uint8
    corrected_image_uint8 = np.clip(corrected_image, 0, 255).astype(np.uint8)
    cv.imwrite(f"{output_path}/corrected_image.png", corrected_image_uint8)

# Paths
white_images_path = r"C:\HTWG_Module\KI\Praktikum\Versuch 2"
dark_image_path = r"C:\HTWG_Module\KI\Praktikum\Versuch 2\dunkelbild.png"
output_path = r"C:\HTWG_Module\KI\Praktikum\Versuch 2"

# Calculate the white image
white_image = calculate_white_image(white_images_path, dark_image_path, output_path)

# example
correct_image("Graubild.png", dark_image_path, white_image, output_path)

