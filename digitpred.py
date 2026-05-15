import tensorflow as tf
from tensorflow.keras import Sequential
from tensorflow.keras.layers import Flatten, Dense
import matplotlib.pyplot as plt

(train_images, train_labels), (test_images, test_labels) = tf.keras.datasets.mnist.load_data()

train_images = train_images / 255.0
test_images = test_images / 255.0

neural_network = Sequential([
    Flatten(input_shape=(28, 28)),
    Dense(128, activation="relu"),
    Dense(10, activation="softmax")
])

neural_network.compile(
    optimizer="adam",
    loss="sparse_categorical_crossentropy",
    metrics=["accuracy"]
)

neural_network.fit(train_images, train_labels, epochs=5)

loss_value, accuracy_value = neural_network.evaluate(test_images, test_labels)

print(f"Model Accuracy: {accuracy_value}")

result = neural_network.predict(test_images)

plt.imshow(test_images[0], cmap="binary")
plt.title(f"Predicted Digit: {result[0].argmax()}")
plt.axis("off")
plt.show()