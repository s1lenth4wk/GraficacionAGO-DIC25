import cv2 as cv
import numpy as np
import math

#Escalar a 2
#Rotar 45
#Filtro bilinear

# Cargar la imagen en escala de grises
img = cv.imread('imagen.jpg', 0)
# Obtener el tamaño de la imagen
x, y = img.shape
# Definir el factor de escala
scale_x, scale_y = 2, 2
# Crear una nueva imagen para almacenar el escalado
scaled_img = np.zeros((int(x * scale_y), int(y * scale_x)), dtype=np.uint8)

# Aplicar el escalado
#for i in range(x):
#    for j in range(y):
                   #orig_x = int(i * scale_y)
                   #orig_y = int(j * scale_x)
#                   scaled_img[i*2, j*2] = img[i, j]
                   
#Rotar 45
xx, yy = scaled_img.shape
cy, cx = int(xx  // 2), int(yy  // 2)
angle = 45
theta = math.radians(angle)
for i in range(x):
    for j in range(y):
        new_x = int(((j * math.cos(theta) + i * math.sin(theta))+100)*2) 
        new_y = int(((- j * math.sin(theta) + i * math.cos(theta))+100)*2)
        if 0 <= new_x < yy and 0 <= new_y < xx:
            scaled_img[new_y, new_x] = img[i, j]

#Filtro bilinear
for i in  range(x*2):
    for j in range(y*2):
            if scaled_img[i-1,j-1] == 0:
                if scaled_img[i-2,j] and scaled_img[i,j]:
                    scaled_img[i-1,j-1] = int((int(scaled_img[i-2,j]) + int(scaled_img[i,j]))/2)

# Mostrar la imagen original y la escalada
cv.imshow('Imagen Original', img)
cv.imshow('Imagen Escalada (modo raw)', scaled_img)
cv.waitKey(0)
cv.destroyAllWindows()