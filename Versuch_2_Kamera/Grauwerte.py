import cv2 as cv
import matplotlib.pyplot as plt
import numpy as np

image = cv.imread('Graubild.png')

print("Min: ", image.min())
print("Max: ", image.max())
print("Mean: ", image.mean())
print("Std: ", image.std())

# 95 Pixel breite
weissgrau = image[:,0:95]
hellgrau = image[:,180:275]
mittelgrau = image[:,380:475]
dunkelgrau = image[:,545:640]

cv.imwrite("ubDunkelgrau.png", dunkelgrau)
cv.imwrite("ubMittelgrau.png", mittelgrau)
cv.imwrite("ubHellgrau.png", hellgrau)
cv.imwrite("ubWeissgrau.png", weissgrau)

print("Dunkelgrau: STD: %f | Mean: %f" %(np.std(dunkelgrau),np.mean(dunkelgrau)))
print("Mittelgrau: STD: %f | Mean: %f" %(np.std(mittelgrau),np.mean(mittelgrau)))
print("Hellgrau: STD: %f | Mean: %f" %(np.std(hellgrau),np.mean(hellgrau)))
print("Weissgrau: STD: %f | Mean: %f" %(np.std(weissgrau),np.mean(weissgrau)))