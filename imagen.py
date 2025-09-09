import cv2 as cv

img = cv.imread('imagen.jpg')
cv.imshow('Image', img)
cv.waitKey(0)
cv.destroyAllWindows()