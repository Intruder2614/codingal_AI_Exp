import cv2

photo = cv2.imread("example.jpg")

black_white = cv2.cvtColor(photo, cv2.COLOR_BGR2GRAY)

final_image = cv2.resize(black_white, (224, 224))

cv2.imshow("Edited Image", final_image)

pressed_key = cv2.waitKey(0)

if pressed_key == ord("s"):

    cv2.imwrite("output_image.jpg", final_image)

    print("Processed image saved successfully.")

else:

    print("Image was not saved.")

cv2.destroyAllWindows()

print(f"Final Image Size: {final_image.shape}")