import cv2 as cv
import numpy as np
import random 
import math
from math import sqrt

img = np.ones((500, 500, 3), dtype=np.uint8)*255 
circulo1_x = random.randint(20, 480)
circulo1_y = random.randint(20, 480)
circulo2_x = 20
circulo2_y = 490
direction_x = 1
direction_y = 1
for i in range(4000):
    # Movimiento del circulo1
    circulo1_x += direction_x
    circulo1_y += direction_y
    if circulo1_x >= 480 or circulo1_x <= 20:
        direction_x *= -1
        direction_x += random.randint(-1, 1)
    if circulo1_y >= 480 or circulo1_y <= 20:
        direction_y *= -1
        direction_y += random.randint(-1, 1)
    img = np.ones((500, 500, 3), dtype=np.uint8)*255
    cv.circle(img, (circulo1_x, circulo1_y), 20, (0,234,21), -1)
    # cv.circle parameters: image, center, radius, color, thickness

    # Movimiento del circulo2
   
    

    cv.circle(img, (circulo2_x, circulo2_y), 30, (255,0,0), -1)
    cv.putText(img, 'x= '+str(circulo1_x)+', y= '+str(circulo1_y), (circulo1_x-20, circulo1_y-30), cv.FONT_HERSHEY_SIMPLEX, 0.5, (0,0,0), 1)
    cv.imshow('img', img)
    cv.waitKey(10)

cv.waitKey(0)
cv.destroyAllWindows()