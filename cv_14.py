#  Writing and Saving a Video using OpenCV
import cv2

video = cv2.VideoCapture('a_dancing_peacock (1).mp4')

fourcc = cv2.VideoWriter_fourcc(*'mp4v')

output = cv2.VideoWriter(
    'Output.mp4',
    fourcc,
    25.0,
    (1920,1080)
)

while video.isOpened():

    ret, frame = video.read()

    if ret:

        frame = cv2.resize(frame, (1920,1080))

        output.write(frame)

        cv2.imshow('Frame', frame)

        if cv2.waitKey(10) & 0xFF == ord('s'):
            break

    else:
        break

video.release()
output.release()

cv2.destroyAllWindows()