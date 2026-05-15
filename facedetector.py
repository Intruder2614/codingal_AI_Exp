import cv2

face_detector = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

webcam = cv2.VideoCapture(0)

if not webcam.isOpened():

    print("Webcam could not be started.")

    exit()

while True:

    status, video_frame = webcam.read()

    if not status:

        print("Unable to capture video frame.")

        break

    gray_video = cv2.cvtColor(video_frame, cv2.COLOR_BGR2GRAY)

    face_list = face_detector.detectMultiScale(
        gray_video,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(30, 30)
    )

    for (x, y, w, h) in face_list:

        cv2.rectangle(
            video_frame,
            (x, y),
            (x + w, y + h),
            (0, 255, 255),
            2
        )

    total_faces = len(face_list)

    text_font = cv2.FONT_HERSHEY_SIMPLEX

    cv2.putText(
        video_frame,
        f"Detected Faces: {total_faces}",
        (10, 35),
        text_font,
        1,
        (0, 255, 0),
        2,
        cv2.LINE_AA
    )

    cv2.imshow("Face Counter System", video_frame)

    button = cv2.waitKey(1) & 0xFF

    if button == ord("q"):

        break

webcam.release()

cv2.destroyAllWindows()