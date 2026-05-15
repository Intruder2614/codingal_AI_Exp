import cv2

def apply_filter(image, mode):

    filtered = image.copy()

    if mode == "red":

        filtered[:, :, 0] = 0
        filtered[:, :, 1] = 0

    elif mode == "blue":

        filtered[:, :, 1] = 0
        filtered[:, :, 2] = 0

    elif mode == "green":

        filtered[:, :, 0] = 0
        filtered[:, :, 2] = 0

    elif mode == "increase_red":

        filtered[:, :, 2] = cv2.add(
            filtered[:, :, 2],
            60
        )

    elif mode == "decrease_blue":

        filtered[:, :, 0] = cv2.subtract(
            filtered[:, :, 0],
            60
        )

    return filtered

photo = cv2.imread("example.jpg")

if photo is None:

    print("Error: Image file not found.")

else:

    current_filter = "original"

    print("Keyboard Controls:")
    print("r -> Red Filter")
    print("b -> Blue Filter")
    print("g -> Green Filter")
    print("i -> Increase Red")
    print("d -> Decrease Blue")
    print("q -> Quit Program")

    while True:

        output = apply_filter(photo, current_filter)

        cv2.imshow("Photo Filter Application", output)

        pressed_key = cv2.waitKey(1) & 0xFF

        if pressed_key == ord("r"):

            current_filter = "red"

        elif pressed_key == ord("b"):

            current_filter = "blue"

        elif pressed_key == ord("g"):

            current_filter = "green"

        elif pressed_key == ord("i"):

            current_filter = "increase_red"

        elif pressed_key == ord("d"):

            current_filter = "decrease_blue"

        elif pressed_key == ord("q"):

            print("Program Closed Successfully.")

            break
            
    cv2.destroyAllWindows()