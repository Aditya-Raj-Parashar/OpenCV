import cv2


cb_img = cv2.imread("checkerboard_color.png")
coke_img = cv2.imread("coca-cola-logo.png")



# win1 = cv2.namedWindow("w1")#creating window
# cv2.imshow(win1, cb_img)#showing image in that window
# cv2.waitKey(2000)#wait for 2000 ms = 2 seconds
# cv2.destroyAllWindows()#close the window



# win2 = cv2.namedWindow("w2")#creating window
# cv2.imshow(win2, coke_img)#showing image in that window
# cv2.waitKey(0)#wait until any key is pressed
# cv2.destroyAllWindows()#close the window
# stop = 1

win3 = cv2.namedWindow("w3") # creating window
on = True
while on:
    cv2.imshow(win3, coke_img) # showing image in that window
    key = cv2.waitKey(1) # wait until any key is pressed
    if key == ord('q'):
        on = False
cv2.destroyWindow() # close the windowq