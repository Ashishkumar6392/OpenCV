#  Applying Gaussian Blur Filter on an Image using OpenCV
import cv2

img = cv2.imread('Highway in the nature.jpeg')
resize = cv2.resize(img,(500,500))
ksize = (7,7)
sigmax = 8
sigmay = 8

blur = cv2.GaussianBlur(resize,ksize,sigmax)
cv2.imshow('Input',resize)
cv2.imshow('Output',blur)
cv2.waitKey(0)
cv2.destroyAllWindows()