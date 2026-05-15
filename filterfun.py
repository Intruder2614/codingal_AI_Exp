import cv2

def apply_filter(img, mode):

    result = img.copy()

    if mode == "red":
        result[:, :, 0] = 0
        result[:, :, 1] = 0

    elif mode == "blue":
        result[:, :, 1] = 0
        result[:, :, 2] = 0

    elif mode == "green":
        result[:, :, 0] = 0
        result[:, :, 2] = 0

    elif mode == "more_red":
        result[:, :, 2] = cv2.add(result[:, :, 2], 60)

    elif mode == "less_blue":
        result[:, :, 0] = cv2.subtract(result[:, :, 0], 60)

    return result

img = cv2.imread("example.jpg")

if img is None:

    print("Image not found. Check the file name or path.")

else:

    current_mode = "normal"

    print("Press Keys:")
    print("r -> Red Filter")
    print("b -> Blue Filter")
    print("g -> Green Filter")
    print("i -> Increase Red")
    print("d -> Decrease Blue")
    print("q -> Quit")

    while True:

        edited = apply_filter(img, current_mode)

        cv2.imshow("Image Filters", edited)

        key = cv2.waitKey(0)

        if key == ord("r"):
            current_mode = "red"

        elif key == ord("b"):
            current_mode = "blue"

        elif key == ord("g"):
            current_mode = "green"

        elif key == ord("i"):
            current_mode = "more_red"

        elif key == ord("d"):
            current_mode = "less_blue"

        elif key == ord("q"):
            print("Program Ended")
            break

        else:
            print("Invalid key entered.")

    cv2.destroyAllWindows()