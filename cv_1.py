#  Reading and resizing an image using OpenCV

import cv2

img = cv2.imread('Highway in the nature.jpeg')
print("Dimensions: ", img.shape)

width = 400
height = 400
dim = (width, height)
resized = cv2.resize(img, dim)
cv2.imshow("window" ,resized)

cv2.waitKey(0)
cv2.destroyAllWindows()
