import cv2
import numpy as np

cap = cv2.VideoCapture(1, cv2.CAP_DSHOW)
cap.set(3, 640)  # Width
cap.set(4, 480)  # Height
cap.set(10, 150)  # Brightness (keep within 0-255)
 
myColors = [
    [23, 71, 60, 142, 229, 255],
   # [23, 102, 60, 125, 229, 255],
   # [35, 59, 60, 179, 229, 255],
   # [140, 59, 60, 179, 229, 255],
   # [0, 98, 120, 13, 161, 255],
   # [0, 73, 144, 6, 200, 223],
]
myColorsvalues=[
    #[255,191,0],
    [127,255,0],
    #[0,215,255],
    #[147,20,255],
    #[0,69,255],
    #[60,20,220]
    ]
mypoint=[]             #[x,y,colorid]
def getContours(mask, imgResult):
    contours, _ = cv2.findContours(
        mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE
    )
    x,y,w,h=0,0,0,0
    for cnt in contours:
        area = cv2.contourArea(cnt)
        if area > 1500:
            cv2.drawContours(imgResult, cnt, -1, (255, 0, 0), 3)
            peri = cv2.arcLength(cnt,True)
            approx=cv2.approxPolyDP(cnt,0.02*peri,True)
            x,y,w,h = cv2.boundingRect(approx)
    return x+w//2,y            
def findColor(img, myColors, imgResult):
    imgHSV = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    count=0
    newpoint=[]
    for color in myColors:
        lower = np.array(color[0:3])
        upper = np.array(color[3:6])
        mask = cv2.inRange(imgHSV, lower, upper)
        x,y=getContours(mask, imgResult)
        cv2.circle(imgResult,(x,y),10,myColorsvalues[count],cv2.FILLED)
        if x!=0 and y!=0:
            newpoint.append([x,y,count])
        count+=1
    return newpoint

def draw(mypoint,myColorsvalues):
    for point in mypoint:
        cv2.circle(imgContour,(point[0],point[1]),10,myColorsvalues[point[2]],cv2.FILLED)
while True:
    success, img = cap.read()
    if not success:
        continue

    imgContour = img.copy()
    newpoint = findColor(img, myColors, imgContour)
    if len(newpoint)!=0:
        for newP in newpoint:
            mypoint.append(newP)
    if len(mypoint)!=0:
        draw(mypoint,myColorsvalues)
    cv2.imshow("Result", imgContour)

    # Press 'q' to exit cleanly
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()