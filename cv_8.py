# Applying Binary Thresholding on an Image using OpenCV
import cv2
import numpy as np
from torch.nn.functional import threshold

img = cv2.imread('Highway in the nature.jpeg',0)
threshold_value = 200
_,binary_threshold = cv2.threshold(img,threshold_value,255,cv2.THRESH_BINARY)

cv2.imshow('Original',img)
cv2.imshow('Binary Threshold',binary_threshold)
cv2.waitKey(0)
cv2.destroyAllWindows()
