# -*- coding: utf-8 -*-
"""
Created on Sun Apr 27 19:06:01 2025

TODO (1) 
Speichern Sie das Bild für die Weiterverarbeitung und für das Notebook (Befehl: cv.imwrite()) im verlustfreien Format png ab.
Schreiben Sie eine Routine, die das Bild einliest (Befehl: pyopencv.imread()) und die einzelnen Grauwertstufen als Unterbilder aus dem Originalbild ausliest.
Bestimmen Sie für jede Stufe den Mittelwert und die Standardabweichung der Grauwerte und tragen Sie diese in eine Tabelle ein.

@author: tiemo
"""

import cv2 as cv
import numpy as np

# Number of grayscale levels
num_levels = 10
level_stats = []

# Read each saved image to calculate the mean and standard deviation for each sub-image
for nummer in range(10):
    
    image = cv.imread(f'Grau_{nummer}.png', cv.IMREAD_GRAYSCALE)
    if image is None:
        raise FileNotFoundError(f"Grau Bild nicht gefunden: {image}")
        
    # Split the image into num_levels sub-images based on height
    level_height = image.shape[0] // num_levels  # Calculate height for each level
    for j in range(num_levels):
        # Extract sub-image for each gray level
        sub_image = image[j * level_height: (j + 1) * level_height, :]

        # Calculate mean and standard deviation
        mean = np.mean(sub_image)
        stddev = np.std(sub_image)
        level_stats.append((mean, stddev))

for i, (mean, stddev) in enumerate(level_stats):
    image_num = i // num_levels + 1
    level_num = i % num_levels + 1
    print(f'Image {image_num}, Level {level_num}: Mean = {mean:.2f}, StdDev = {stddev:.2f}')
    
    
    