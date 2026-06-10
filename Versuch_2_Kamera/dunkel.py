# -*- coding: utf-8 -*-
"""
Created on Sun Apr 27 19:22:03 2025

TODO (2) 
Schreiben Sie eine Routine, die die 10 Bilder einliest, in double umwandelt, die Farbbilder in Grauwertbilder umrechnet und ihren pixelweisen Mittelwert berechnet. Stellen Sie das Dunkelbild kontrastmaximiert in Ihrem Notebook dar.
Schreiben Sie eine Routine, die das Dunkelbild einliest, von einem Eingabebild subtrahiert und das korrigierte Bild abspeichert.

@author: tiemor
"""

import cv2 as cv
import numpy as np

grayscale_images = []

for nummer in range(10):
    img = cv.imread(f'Dunkel_{nummer}.png')
    grayscale_img = cv.cvtColor(img, cv.COLOR_BGR2GRAY).astype(float)  # Convert to grayscale
    grayscale_images.append(grayscale_img)  # Store in the list

mean_image = np.mean(grayscale_images, axis=0)

# contrast maximized
normalized_mean_image = mean_image / np.max(mean_image)
cv.imshow('Mean Image (Normalized)', normalized_mean_image)
cv.waitKey(0)  # Wait for a key press to close the window
cv.destroyAllWindows()

cv.imwrite('dark_image.png', mean_image.astype(np.uint8))

# Subtract the Dark Image from an Input Image
def subtract_dark_image(input_image_path, dark_image_path, output_image_path):
    input_image = cv.imread(input_image_path).astype(float)
    dark_image = cv.imread(dark_image_path).astype(float)

    # Subtract the dark image from the input image
    corrected_image = cv.subtract(input_image, dark_image)

    # Convert corrected image to uint8
    corrected_image_uint8 = np.clip(corrected_image, 0, 255).astype(np.uint8)
    cv.imwrite(output_image_path, corrected_image_uint8)

subtract_dark_image('Graubild.png', 'dark_image.png', 'corrected_image.png')
