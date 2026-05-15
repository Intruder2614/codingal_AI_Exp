import cv2

detector = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

camera = cv2.VideoCapture(0)

if not camera.isOpened():

    print("Unable to access webcam.")

    exit()

while True:

    success, image = camera.read()

    if not success:

        print("Camera frame could not be captured.")

        break

    gray_frame = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    detected_faces = detector.detectMultiScale(
        gray_frame,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(30, 30)
    )

    for (x, y, width, height) in detected_faces:

        cv2.rectangle(
            image,
            (x, y),
            (x + width, y + height),
            (0, 255, 0),
            2
        )

    cv2.imshow("Live Face Detection", image)

    pressed_key = cv2.waitKey(1) & 0xFF

    if pressed_key == ord("q"):

        break

camera.release()

cv2.destroyAllWindows()