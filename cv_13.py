#  Reading and Displaying a Video using OpenCV
import cv2

path = r"a_dancing_peacock (1).mp4"

video = cv2.VideoCapture(path)

while True:

    ret, frame = video.read()

    if not ret:
        print("Video Finished")
        break

    frame = cv2.resize(frame, (800, 720))

    cv2.imshow("Output", frame)

    # q press karne par close
    if cv2.waitKey(25) & 0xFF == ord('q'):
        break

video.release()
cv2.destroyAllWindows()