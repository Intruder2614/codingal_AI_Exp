import cv2
import mediapipe as mp

hand_module = mp.solutions.hands

hand_tracker = hand_module.Hands(
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

drawing_tools = mp.solutions.drawing_utils

camera = cv2.VideoCapture(0)

if not camera.isOpened():

    print("Webcam access failed.")

    exit()

print("Hand Detection Started. Press q to stop.")

def identify_hand_pose(hand_points):

    points = hand_points.landmark

    finger_tips = [4, 8, 12, 16, 20]

    finger_joints = [2, 6, 10, 14, 18]

    active_fingers = 0

    if abs(points[finger_tips[0]].x - points[finger_joints[0]].x) > 0.04:

        active_fingers += 1

    for index in range(1, 5):

        if points[finger_tips[index]].y < points[finger_joints[index]].y:

            active_fingers += 1

    if active_fingers >= 4:

        return "Palm Open"

    elif active_fingers <= 1:

        return "Fist Closed"

    else:

        return "Half Open"

while True:

    success, live_frame = camera.read()

    if not success:

        print("Frame capture error.")

        break

    live_frame = cv2.flip(live_frame, 1)

    frame_height, frame_width, _ = live_frame.shape

    rgb_frame = cv2.cvtColor(live_frame, cv2.COLOR_BGR2RGB)

    tracking_result = hand_tracker.process(rgb_frame)

    current_gesture = "No Hand Found"

    if tracking_result.multi_hand_landmarks and tracking_result.multi_handedness:

        for hand_number, landmarks in enumerate(tracking_result.multi_hand_landmarks):

            hand_side = tracking_result.multi_handedness[
                hand_number
            ].classification[0].label

            current_gesture = identify_hand_pose(landmarks)

            drawing_tools.draw_landmarks(
                live_frame,
                landmarks,
                hand_module.HAND_CONNECTIONS
            )

            finger_marks = [4, 8, 12, 16, 20]

            for mark in finger_marks:

                point = landmarks.landmark[mark]

                x_axis = int(point.x * frame_width)

                y_axis = int(point.y * frame_height)

                cv2.circle(
                    live_frame,
                    (x_axis, y_axis),
                    10,
                    (255, 0, 255),
                    cv2.FILLED
                )

                cv2.putText(
                    live_frame,
                    str(mark),
                    (x_axis - 5, y_axis - 15),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.5,
                    (255, 255, 0),
                    2
                )

            wrist_point = landmarks.landmark[0]

            wrist_x = int(wrist_point.x * frame_width)

            wrist_y = int(wrist_point.y * frame_height)

            cv2.putText(
                live_frame,
                f"{hand_side} Hand",
                (wrist_x - 40, wrist_y + 30),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 0),
                2
            )

    if current_gesture in ["Palm Open", "Fist Closed"]:

        text_color = (0, 255, 0)

    else:

        text_color = (0, 165, 255)

    cv2.putText(
        live_frame,
        f"Gesture: {current_gesture}",
        (10, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        text_color,
        2
    )

    cv2.imshow("Realtime Hand Gesture Detector", live_frame)

    pressed_button = cv2.waitKey(1) & 0xFF

    if pressed_button == ord("q"):

        break

camera.release()

cv2.destroyAllWindows()