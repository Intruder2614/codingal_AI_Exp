import cv2
import numpy as np
import matplotlib.pyplot as plt

photo = cv2.imread("example.jpg")

rgb_photo = cv2.cvtColor(photo, cv2.COLOR_BGR2RGB)

height, width = photo.shape[:2]

middle_point = (width // 2, height // 2)

rotation_matrix = cv2.getRotationMatrix2D(
    middle_point,
    45,
    1.0
)

rotated_photo = cv2.warpAffine(
    photo,
    rotation_matrix,
    (width, height)
)

rotated_rgb = cv2.cvtColor(
    rotated_photo,
    cv2.COLOR_BGR2RGB
)

plt.imshow(rotated_rgb)

plt.title("45 Degree Rotated Image")

plt.axis("off")

plt.show()

light_matrix = np.ones(
    photo.shape,
    dtype="uint8"
) * 50

enhanced_photo = cv2.add(
    photo,
    light_matrix
)

enhanced_rgb = cv2.cvtColor(
    enhanced_photo,
    cv2.COLOR_BGR2RGB
)

plt.imshow(enhanced_rgb)

plt.title("Brightness Enhanced Image")

plt.axis("off")

plt.show()