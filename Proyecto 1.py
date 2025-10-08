# Proyecto 1: A través de la segmentación de color, hacer que el flujo de movimiento
# deje un rastro de color (como si fuera un pincel).

import cv2 as cv
import numpy as np
cap = cv.VideoCapture(0)
pts = []
while(True):
    ret, img = cap.read()
    if ret:
        cv.imshow('video', img)
        hsv = cv.cvtColor(img, cv.COLOR_BGR2HSV)
        uba=(120, 255, 255)
        ubb=(80, 40 ,40)
        mask = cv.inRange(hsv, ubb, uba)
        res = cv.bitwise_and(img, img, mask=mask)
        cv.imshow('res', res)
        cv.imshow('mask', mask)
        k =cv.waitKey(1) &  0xFF
        if k == 27 :
            break

        for i in range(1, len(pts)):
            cv.line(img, pts[i-1], pts[i], (255,0,0), 2)
            #cv.lin parametros de la linea (imagen, punto inicial, punto final, color, grosor)

        

    else:
        break
cap.release()
cv.destroyAllWindows()