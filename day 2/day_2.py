import cv2

cb_img = cv2.imread("checkerboard_18x18.png",0)

window1= cv2.namedWindow("w1")

cv2.imshow("w1",cb_img)
cv2.waitKey(0)
cv2.destroyAllWindows()