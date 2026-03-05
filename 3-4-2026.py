import cv2

flame = cv2.imread("flame.png")
gray=cv2.cvtColor(flame,cv2.COLOR_BGR2GRAY)

(rows,column) = flame.shape[:2]
M = cv2.getRotationMatrix2D((column/2,rows/2), 45, 1)
result = cv2.warpAffine(flame,M, (column,rows))
edges = cv2.Canny(flame, 100, 200)
hsv=cv2.cvtColor(flame,cv2.COLOR_BGR2HSV)

cv2.imshow("Image", flame)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

cv2.imshow("Gray", gray)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

cv2.imshow("Rotation",result)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

cv2.imshow("HSV",hsv)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

cv2.imshow("Edge",edges)
cv2.waitKey(0)
cv2.destroyAllWindows()