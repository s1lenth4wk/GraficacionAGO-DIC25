import cv2 as cv 

rostro = cv.CascadeClassifier('haarcascade_frontalface_alt.xml')
cap = cv.VideoCapture(0)

while True:
    ret, img = cap.read()
    gris = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
    rostros = rostro.detectMultiScale(gris, 1.3, 5)
    
    for(x,y,w,h) in rostros:
        res = int((w+h)/8)

        pupila1x = x + int(w*0.3)
        pupila1y = y + int(h*0.4)
        pupila2x = x + int(w*0.7)
        pupila2y = pupila1y

        img = cv.rectangle(img, (x,y), (x+w, y+h), (234, 23,23), 5)
        img = cv.rectangle(img, (x,int(y+h/2)), (x+w, y+h), (0,255,0),5 )
        img = cv.circle(img, (x + int(w*0.3), y + int(h*0.4)) , int((w/8+h/8)/2)+1, (0, 0, 0), 2 )
        img = cv.circle(img, (x + int(w*0.7), y + int(h*0.4)) , int((w/8+h/8)/2)+1, (0, 0, 0), 2 )
        img = cv.circle(img, (pupila1x, pupila1y) , int((w/8+h/8)/2), (255, 255, 255), -1 )
        img = cv.circle(img, (pupila2x, pupila2y) , int((w/8+h/8)/2), (255, 255, 255), -1 )
        #if (pupila1x < pupila1x+10 and pupila2x < pupila2x+10):
            #while (ret):
                #img = cv.circle(img, (pupila1x+1, pupila1y) , 5, (0, 0, 255), -1 )
                #img = cv.circle(img, (pupila2x+1, pupila2y) , 5, (0, 0, 255), -1 )

    cv.imshow('img', img)
    if cv.waitKey(1)== ord('q'):
        break
    
cap.release
cv.destroyAllWindows()