import cv2
import matplotlib.pyplot as plt

photo_path = "example.jpg"

photo = cv2.imread(photo_path)

rgb_photo = cv2.cvtColor(photo, cv2.COLOR_BGR2RGB)

img_height, img_width, _ = rgb_photo.shape

box1_w, box1_h = 150, 150
start_point1 = (20, 20)
end_point1 = (start_point1[0] + box1_w, start_point1[1] + box1_h)

cv2.rectangle(rgb_photo, start_point1, end_point1, (0, 255, 255), 3)

box2_w, box2_h = 200, 150
start_point2 = (img_width - box2_w - 20, img_height - box2_h - 20)
end_point2 = (start_point2[0] + box2_w, start_point2[1] + box2_h)

cv2.rectangle(rgb_photo, start_point2, end_point2, (255, 0, 255), 3)

mid_x1 = start_point1[0] + box1_w // 2
mid_y1 = start_point1[1] + box1_h // 2

mid_x2 = start_point2[0] + box2_w // 2
mid_y2 = start_point2[1] + box2_h // 2

cv2.circle(rgb_photo, (mid_x1, mid_y1), 15, (0, 255, 0), -1)
cv2.circle(rgb_photo, (mid_x2, mid_y2), 15, (0, 255, 0), -1)

cv2.line(rgb_photo, (mid_x1, mid_y1), (mid_x2, mid_y2), (0, 255, 0), 3)

text_style = cv2.FONT_HERSHEY_SIMPLEX

cv2.putText(
    rgb_photo,
    "Area 1",
    (start_point1[0], start_point1[1] - 10),
    text_style,
    0.7,
    (255, 255, 255),
    2,
    cv2.LINE_AA
)

cv2.putText(
    rgb_photo,
    "Area 2",
    (start_point2[0], start_point2[1] - 10),
    text_style,
    0.7,
    (255, 255, 255),
    2,
    cv2.LINE_AA
)

cv2.putText(
    rgb_photo,
    "Point 1",
    (mid_x1 - 40, mid_y1 + 40),
    text_style,
    0.6,
    (0, 255, 0),
    2,
    cv2.LINE_AA
)

cv2.putText(
    rgb_photo,
    "Point 2",
    (mid_x2 - 40, mid_y2 + 40),
    text_style,
    0.6,
    (0, 255, 0),
    2,
    cv2.LINE_AA
)

arrow_top = (img_width - 50, 20)
arrow_bottom = (img_width - 50, img_height - 20)

cv2.arrowedLine(rgb_photo, arrow_top, arrow_bottom, (255, 255, 0), 3, tipLength=0.05)

cv2.arrowedLine(rgb_photo, arrow_bottom, arrow_top, (255, 255, 0), 3, tipLength=0.05)

label_position = (
    arrow_top[0] - 170,
    (arrow_top[1] + arrow_bottom[1]) // 2
)

cv2.putText(
    rgb_photo,
    f"Image Height: {img_height}px",
    label_position,
    text_style,
    0.8,
    (255, 255, 0),
    2,
    cv2.LINE_AA
)

plt.figure(figsize=(12, 8))

plt.imshow(rgb_photo)

plt.title("Image Annotation with Shapes and Labels")

plt.axis("off")

plt.show()