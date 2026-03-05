import cv2

flame = cv2.imread("flame.png")
line = cv2.line(flame, (0,0),(100,100),(255,255,255),5)
rectangle = cv2.rectangle(flame, (100,100),(200,200),(255,255,0),-5)
circle = cv2.circle(flame, (50,150),50,(84,101,255), 10)
text = cv2.putText(flame,"CK", (75,250),cv2.FONT_HERSHEY_COMPLEX, 1, (255,255,255), 3, cv2.LINE_AA)

cv2.imshow("Image",flame)
cv2.waitKey(0)
cv2.destroyAllWindows()