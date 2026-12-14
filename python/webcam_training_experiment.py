import os
import tensorflow as tf
import matplotlib.pyplot as plt
import numpy as np
import cv2
from tensorflow.keras.layers import Dense, Flatten
from tensorflow.keras.applications import InceptionV3
from tensorflow.keras.optimizers import Adam


# Loading the data
data_dir = os.environ.get("MUSHROOM_DATA_DIR", "dataset/Front")


img_height, img_width = 180, 180
batch_size = 32

train_data = tf.keras.utils.image_dataset_from_directory(
    data_dir,
    validation_split=0.1,
    subset="training",
    seed=123,
    label_mode='binary',
    image_size=(img_height, img_width),
    batch_size=batch_size
)

validation_data = tf.keras.utils.image_dataset_from_directory(
    data_dir,
    validation_split=0.1,
    subset="validation",
    seed=123,
    label_mode='binary',
    image_size=(img_height, img_width),
    batch_size=batch_size
)

class_names = train_data.class_names
print(class_names)

# Define the InceptionV3 model
inception_model = InceptionV3(include_top=False,
                              input_shape=(img_height, img_width, 3),
                              pooling='avg',
                              classes=2,  # Binary classification
                              weights='imagenet')

# Freeze the layers of the InceptionV3 model
for layer in inception_model.layers:
    layer.trainable = False

# Build your own model on top of InceptionV3
model = tf.keras.Sequential([
    inception_model,
    Flatten(),
    Dense(512, activation='relu'),
    Dense(1, activation='sigmoid')
])

model.summary()

# Compile the model
model.compile(optimizer=Adam(learning_rate=0.00001),
              loss='binary_crossentropy',
              metrics=['accuracy'])

# Train the model
epochs = 10
history = model.fit(
    train_data,
    validation_data=validation_data,
    epochs=epochs
)
# Capture image from camera
camera = cv2.VideoCapture(0)
return_value, image = camera.read()
cv2.imwrite('captured_image.jpg', image)
del camera

# Load and preprocess the captured image for prediction
image = cv2.imread('captured_image.jpg')
plt.imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
plt.show()

# Load and preprocess an image for prediction
#plt.imshow(image)
#plt.show()

image_resized = cv2.resize(image, (img_height, img_width))
scaled_image = image_resized / 255
image = np.expand_dims(image_resized, axis=0)
print(image.shape)

# Make predictions
y_hat = model.predict(np.expand_dims(image_resized, axis=0))
print(y_hat)

# Plot accuracy
fig = plt.figure()
plt.plot(history.history['accuracy'], color='teal', label='accuracy')
plt.plot(history.history['val_accuracy'], color='orange', label='val_accuracy')
fig.suptitle('Accuracy', fontsize=15)
plt.legend(loc="upper left")
plt.show()

# Plot loss
fig = plt.figure()
plt.plot(history.history['loss'], color='teal', label='loss')
plt.plot(history.history['val_loss'], color='orange', label='val_loss')
fig.suptitle('Loss', fontsize=15)
plt.legend(loc="upper left")
plt.show()
