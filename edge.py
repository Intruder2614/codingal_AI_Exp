import cv2
import numpy as np
import matplotlib.pyplot as plt

def show_output(title, img):

    plt.figure(figsize=(8, 8))

    if len(img.shape) == 2:
        plt.imshow(img, cmap="gray")

    else:
        plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))

    plt.title(title)

    plt.axis("off")

    plt.show()

def image_processing_menu(photo_path):

    photo = cv2.imread(photo_path)

    if photo is None:
        print("Unable to load the image.")
        return

    gray_photo = cv2.cvtColor(photo, cv2.COLOR_BGR2GRAY)

    show_output("Grayscale Version", gray_photo)

    print("Choose an Image Processing Option:")
    print("1. Sobel Filter")
    print("2. Canny Detection")
    print("3. Laplacian Filter")
    print("4. Gaussian Blur")
    print("5. Median Blur")
    print("6. Quit")

    while True:

        option = input("Enter option number (1-6): ")

        if option == "1":

            edge_x = cv2.Sobel(gray_photo, cv2.CV_64F, 1, 0, ksize=3)

            edge_y = cv2.Sobel(gray_photo, cv2.CV_64F, 0, 1, ksize=3)

            merged_edges = cv2.bitwise_or(
                edge_x.astype(np.uint8),
                edge_y.astype(np.uint8)
            )

            show_output("Sobel Edge Result", merged_edges)

        elif option == "2":

            print("Enter threshold values for Canny detection.")

            low_value = int(input("Lower Threshold: "))

            high_value = int(input("Upper Threshold: "))

            canny_result = cv2.Canny(gray_photo, low_value, high_value)

            show_output("Canny Edge Result", canny_result)

        elif option == "3":

            laplace_result = cv2.Laplacian(gray_photo, cv2.CV_64F)

            final_laplace = np.abs(laplace_result).astype(np.uint8)

            show_output("Laplacian Result", final_laplace)

        elif option == "4":

            print("Kernel size should be an odd number.")

            blur_size = int(input("Enter Gaussian kernel size: "))

            smooth_result = cv2.GaussianBlur(
                photo,
                (blur_size, blur_size),
                0
            )

            show_output("Gaussian Blur Output", smooth_result)

        elif option == "5":

            print("Kernel size should be an odd number.")

            median_size = int(input("Enter Median kernel size: "))

            median_result = cv2.medianBlur(photo, median_size)

            show_output("Median Blur Output", median_result)

        elif option == "6":

            print("Program Closed.")

            break

        else:

            print("Please enter a valid option between 1 and 6.")

image_processing_menu("example.jpg")