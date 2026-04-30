import tensorflow as tf
import numpy as np
import cv2
import os

model = tf.keras.models.load_model("model/deepfake_resnet.h5")

IMG_SIZE = 128

def predict_image(image_path):

    if not os.path.exists(image_path):
        raise Exception("Image path not found")

    img = cv2.imread(image_path)

    if img is None:
        raise Exception("Failed to read image")

    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    img = cv2.resize(img, (IMG_SIZE, IMG_SIZE))
    img = img / 255.0
    img = np.reshape(img, (1, IMG_SIZE, IMG_SIZE, 3))

    prediction = model.predict(img)[0][0]

    if prediction >= 0.525:
        label = "FAKE"
        confidence = prediction * 100
    else:
        label = "REAL"
        confidence = (1 - prediction) * 100

    return label, round(float(confidence), 2)