import cv2
import matplotlib.pyplot as plt

photo = cv2.imread("example.jpg")

rgb_photo = cv2.cvtColor(photo, cv2.COLOR_BGR2RGB)

plt.imshow(rgb_photo)
plt.title("Original RGB Image")
plt.show()

black_white_photo = cv2.cvtColor(photo, cv2.COLOR_BGR2GRAY)

plt.imshow(black_white_photo, cmap="gray")
plt.title("Black and White Image")
plt.show()

selected_part = photo[100:300, 200:400]

selected_rgb = cv2.cvtColor(selected_part, cv2.COLOR_BGR2RGB)

plt.imshow(selected_rgb)
plt.title("Selected Cropped Area")
plt.show()