import os
import tensorflow as tf
import matplotlib.pyplot as plt
import numpy as np
import cv2
from tensorflow.keras.layers import Dense, Flatten
from tensorflow.keras.applications import InceptionV3  # Import InceptionV3
from tensorflow.keras.optimizers import Adam
import pandas as pd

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

# Compile the model with additional metrics
model.compile(optimizer=Adam(learning_rate=0.00001),
              loss='binary_crossentropy',
              metrics=['accuracy',
                       tf.keras.metrics.Precision(name='precision'),
                       tf.keras.metrics.Recall(name='recall')])

# Train the model
epochs = 10
history = model.fit(
    train_data,
    validation_data=validation_data,
    epochs=epochs
)

# Save the model in the native Keras format
model.save("results_mushroom_inception.h5")

# Print the latest values of metrics
print("Latest values:")
print("Accuracy:", history.history['accuracy'][-1])
print("Validation Accuracy:", history.history['val_accuracy'][-1])
print("Loss:", history.history['loss'][-1])
print("Validation Loss:", history.history['val_loss'][-1])
print("Precision:", history.history['precision'][-1])
print("Validation Precision:", history.history['val_precision'][-1])
print("Recall:", history.history['recall'][-1])
print("Validation Recall:", history.history['val_recall'][-1])

# Save metrics to a DataFrame
metrics_df = pd.DataFrame({
    'epoch': range(1, epochs + 1),
    'accuracy': history.history['accuracy'],
    'val_accuracy': history.history['val_accuracy'],
    'loss': history.history['loss'],
    'val_loss': history.history['val_loss'],
    'precision': history.history['precision'],
    'val_precision': history.history['val_precision'],
    'recall': history.history['recall'],
    'val_recall': history.history['val_recall']
})

# Save DataFrame to an Excel file
metrics_df.to_excel('training_metrics_inception.xlsx', index=False)

# Plot accuracy
plt.figure()
plt.plot(metrics_df['epoch'], metrics_df['accuracy'], label='accuracy', color='teal')
plt.plot(metrics_df['epoch'], metrics_df['val_accuracy'], label='val_accuracy', color='orange')
plt.xlabel('Epoch')
plt.ylabel('Accuracy')
plt.title('Accuracy vs Epoch')
plt.legend()
plt.show()

# Plot loss
plt.figure()
plt.plot(metrics_df['epoch'], metrics_df['loss'], label='loss', color='teal')
plt.plot(metrics_df['epoch'], metrics_df['val_loss'], label='val_loss', color='orange')
plt.xlabel('Epoch')
plt.ylabel('Loss')
plt.title('Loss vs Epoch')
plt.legend()
plt.show()

# Plot precision
plt.figure()
plt.plot(metrics_df['epoch'], metrics_df['precision'], label='precision', color='teal')
plt.plot(metrics_df['epoch'], metrics_df['val_precision'], label='val_precision', color='orange')
plt.xlabel('Epoch')
plt.ylabel('Precision')
plt.title('Precision vs Epoch')
plt.legend()
plt.show()

# Plot recall
plt.figure()
plt.plot(metrics_df['epoch'], metrics_df['recall'], label='recall', color='teal')
plt.plot(metrics_df['epoch'], metrics_df['val_recall'], label='val_recall', color='orange')
plt.xlabel('Epoch')
plt.ylabel('Recall')
plt.title('Recall vs Epoch')
plt.legend()
plt.show()
