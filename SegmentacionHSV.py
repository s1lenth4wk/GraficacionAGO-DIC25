import cv2 as cv

img = cv.imread('mr.png', 1)
hsv = cv.cvtColor(img, cv.COLOR_BGR2HSV)
#Umbrales altos y bajos para el color rojo
uba=(10, 255, 255)
ubb=(0, 60 ,60)
uba2=(180, 255, 255)
ubb2=(172, 60,60)
mask1 = cv.inRange(hsv, ubb, uba)
mask2 = cv.inRange(hsv, ubb2, uba2)
mask = mask1+mask2
res = cv.bitwise_and(img, img, mask=mask)
cv.imshow('mask1', mask1)
cv.imshow('mask2', mask2)
cv.imshow('mask', mask)
cv.imshow('res', res)
cv.waitKey(0)
cv.destroyAllWindows()