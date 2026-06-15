import tensorflow as tf
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
from tensorflow.keras.applications.vgg16 import preprocess_input, decode_predictions
import numpy as np
import matplotlib.pyplot as plt
import time



import os
os.environ["KMP_DUPLICATE_LIB_OK"]="TRUE"
#load saved model
model = load_model('Model_lung.h5')

img_path = '11.png'
img = image.load_img(img_path, target_size=(224, 224))
x = image.img_to_array(img)
x = np.expand_dims(x, axis=0)
x = preprocess_input(x)
preds=model.predict(x)# create a list containing the class labels
print(preds)
class_labels = ['Adenocarcinoma','Large_cell_carcinoma','Normal','squamous_cell_carcinoma']
# find the index of the class with maximum score
pred = np.argmax(preds, axis=-1)
print(pred)
# print the label of the class with maximum score
print(class_labels[pred[0]])

plt.title(class_labels[pred[0]])
plt.imshow(img)
plt.show()







