# Module 21: OpenCV



## 1. Images
- Understanding digital images
- Image formats like JPG, PNG, BMP

## 2. Installing OpenCV
pip install opencv-python


# 3. CV and OpenCV
- Introduction to Computer Vision
- Features and applications of OpenCV

# 4. Reading an Image
import cv2

img = cv2.imread("image.jpg")
cv2.imshow("Image", img)
cv2.waitKey(0)

# 5. Writing an Image
cv2.imwrite("output.jpg", img)


# 6. Resizing an Image
resized = cv2.resize(img, (300,300))

# 7. Morphological Operations
- Erosion
- Noise removal

# 8. Morphological Operations 2
- Dilation
- Opening
- Closing

# 9. Flipping an Image
flip = cv2.flip(img, 1)

# 10. Resizing Based on Aspect Ratio
- Maintaining image quality without distortion

# 11. Resizing Based on Aspect Ratio 2
scale_percent = 50

# 12. Adding Shapes and Text
- Rectangle
- Circle
- Text drawing

# 13. Shifting an Image
shifted = cv2.warpAffine(img, matrix, (cols, rows))

# 14. Image Rotation
rotated = cv2.warpAffine(img, matrix, (cols, rows))

# 15. Thresholding
- Binary image conversion

# 16. Gaussian Blur
- Noise reduction using Gaussian filter

# 17. Median Blur
- Removing salt-and-pepper noise

# 18. Bilateral Filter
- Noise reduction while preserving edges

# 19. Edge Detection
edges = cv2.Canny(img, 100, 200)

# 20. Reading a Video
video = cv2.VideoCapture("video.mp4")

# 21. Writing a Video
out = cv2.VideoWriter(...)

# 22. Accessing the Webcam
camera = cv2.VideoCapture(0)


# 📌 Conclusion
In this module, we learned image processing, filtering, transformations, edge detection, video handling, and webcam access using OpenCV in Python.
