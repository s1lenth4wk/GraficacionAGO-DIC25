import cv2 as cv
import numpy as np
import random 
import math
from math import sqrt

img = np.ones((500, 500, 3), dtype=np.uint8)*255 
circulo1_x = random.randint(20, 480)
circulo1_y = random.randint(20, 480)
circulo2_x = 250
circulo2_y = 250
direction_x = 1
direction_y = 1
previous_x = None
previous_y = None

for i in range(4000):
    # Movimiento del circulo1
    circulo1_x += direction_x
    circulo1_y += direction_y
    if circulo1_x >= 480 or circulo1_x <= 20:
        direction_x *= -1
        #direction_x += 1
        direction_x += random.randint(-1, 1)
    if circulo1_y >= 480 or circulo1_y <= 20:
        direction_y *= -1
        #direction_y += 1
        direction_y += random.randint(-1, 1)
    img = np.ones((500, 500, 3), dtype=np.uint8)*255
    cv.circle(img, (circulo1_x, circulo1_y), 20, (0,234,21), -1)
    distancia = sqrt((circulo2_x - circulo1_x)**2 + (circulo2_y - circulo1_y)**2)
    if distancia < 50:
        if previous_x is not None and previous_y is not None:
            if previous_x > circulo1_x and previous_y > circulo1_y:
                circulo2_x += 3
                circulo2_y -= 3
            elif previous_x < circulo1_x and previous_y < circulo1_y:
                circulo2_x -= 3
                circulo2_y += 3
            elif previous_x > circulo1_x and previous_y < circulo1_y:
                circulo2_x += 3
                circulo2_y += 3
            elif previous_x < circulo1_x and previous_y > circulo1_y:
                circulo2_x -= 3
                circulo2_y -= 3
    # Movimiento del circulo2
    else:
        if circulo2_x < 250:
            circulo2_x += 1
        elif circulo2_x > 250:
            circulo2_x -= 1
        if circulo2_y < 250:
            circulo2_y += 1
        elif circulo2_y > 250:
            circulo2_y -= 1

    # cv.circle parameters: image, center, radius, color, thickness
    # Movimiento del circulo2
    #    if circulo2_x < circulo1_x and circulo2_x > 20:
    #        circulo2_x -= 1 
    #    elif circulo2_x > circulo1_x and circulo2_x < 480:
    #        circulo2_x += 1
    #    if circulo2_y < circulo1_y and circulo2_y > 20:
    #        circulo2_y -= 1
    #    elif circulo2_y > circulo1_y and circulo2_y < 480:
    #        circulo2_y += 1
    #else:
        

    cv.putText(img, 'previous x= '+str(previous_x)+', previous y= '+str(previous_y), (10, 20), cv.FONT_HERSHEY_SIMPLEX, 0.5, (0,0,0), 1)
    previous_x = circulo1_x
    previous_y = circulo1_y

    cv.circle(img, (circulo2_x, circulo2_y), 10, (255,0,0), -1)
    cv.putText(img, 'x= '+str(circulo1_x)+', y= '+str(circulo1_y), (circulo1_x-20, circulo1_y-30), cv.FONT_HERSHEY_SIMPLEX, 0.5, (0,0,0), 1)
    
    cv.imshow('img', img)
    cv.waitKey(10)

cv.waitKey(0)
cv.destroyAllWindows()