# Applying Median Blur Filter on an Image using OpenCV
import cv2

from cv_2 import kernel

img = cv2.imread('Highway in the nature.jpeg')
resize = cv2.resize(img,(520,500))

kernel = 3

blur = cv2.medianBlur(resize,kernel)
cv2.imshow('Input',resize)
cv2.imshow('Output',blur)
cv2.waitKey(0)
cv2.destroyAllWindows()