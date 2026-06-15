# from PyQt5 import QtCore, QtGui, QtWidgets
# from PyQt5.QtWidgets import QFileDialog
# import tensorflow as tf
# from tensorflow.keras.models import load_model
# from tensorflow.keras.preprocessing import image
# from tensorflow.keras.applications.vgg16 import preprocess_input, decode_predictions
# import numpy as np
# import matplotlib
#
# class Ui_Form3(object):
#     def setupUi(self, Form3):
#         Form3.setObjectName("Form3")
#         Form3.resize(934, 742)
#         self.label = QtWidgets.QLabel(Form3)
#         self.label.setGeometry(QtCore.QRect(0, 0, 934, 742))
#         self.label.setText("")
#         self.label.setPixmap(QtGui.QPixmap("33.jpg"))
#         self.label.setScaledContents(True)
#         self.label.setObjectName("label")
#         self.label_3 = QtWidgets.QLabel(Form3)
#         self.label_3.setGeometry(QtCore.QRect(290, 40, 431, 41))
#         font = QtGui.QFont()
#         font.setPointSize(32)
#         font.setBold(True)
#         font.setWeight(75)
#         self.label_3.setFont(font)
#         self.label_3.setStyleSheet("color: rgb(255, 255, 255);")
#         self.label_3.setObjectName("label_3")
#         self.label_4 = QtWidgets.QLabel(Form3)
#         self.label_4.setGeometry(QtCore.QRect(60, 230, 281, 41))
#         font = QtGui.QFont()
#         font.setPointSize(20)
#         font.setBold(True)
#         font.setWeight(75)
#         self.label_4.setFont(font)
#         self.label_4.setStyleSheet("color: rgb(255, 255, 255);")
#         self.label_4.setObjectName("label_4")
#
#         self.selectFileButton = QtWidgets.QPushButton(Form3)
#         self.selectFileButton.setGeometry(QtCore.QRect(360, 360, 201, 51))
#         self.selectFileButton.setStyleSheet("background-color: rgb(179, 0, 89);\n"
#                                             "color: rgb(255, 255, 255);\n"
#                                             "font: 16pt \"Times New Roman\";")
#         self.selectFileButton.setObjectName("selectFileButton")
#         self.selectFileButton.setText("Select Image")
#         self.selectFileButton.clicked.connect(self.select_image)
#
#         self.filePathLabel = QtWidgets.QLabel(Form3)
#         self.filePathLabel.setGeometry(QtCore.QRect(450, 230, 441, 51))
#         self.filePathLabel.setStyleSheet("background-color: rgb(255, 255, 255);\n"
#                                          "color: rgb(0, 0, 0);\n"
#                                          "font: 24pt \"Times New Roman\";")
#         self.filePathLabel.setObjectName("filePathLabel")
#
#         self.nextButton = QtWidgets.QPushButton(Form3)
#         self.nextButton.setGeometry(QtCore.QRect(360, 420, 311, 61))
#         font = QtGui.QFont()
#         font.setPointSize(21)
#         font.setBold(True)
#         font.setWeight(75)
#         self.nextButton.setFont(font)
#         self.nextButton.setStyleSheet("background-color: rgb(179, 0, 89);\n"
#                                       "border-radius:20px")
#         self.nextButton.setObjectName("nextButton")
#         self.nextButton.clicked.connect(self.processing_image)
#         self.retranslateUi(Form3)
#         QtCore.QMetaObject.connectSlotsByName(Form3)
#
#     def retranslateUi(self, Form3):
#         _translate = QtCore.QCoreApplication.translate
#         Form3.setWindowTitle(_translate("Form3", "Form"))
#         self.label_3.setText(_translate("Form3", "LUNG CANCER"))
#         self.label_4.setText(_translate("Form3", "Selected Image:"))
#         self.nextButton.setText(_translate("Form3", "OK"))
#
#     def select_image(self):
#         options = QFileDialog.Options()
#         options |= QFileDialog.DontUseNativeDialog
#         file_name, _ = QFileDialog.getOpenFileName(None, "Select Image", "", "Images (*.png *.jpg *.jpeg *.bmp *.gif);;All Files (*)", options=options)
#         if file_name:
#             self.filePathLabel.setText(file_name)
#
#     # def processing_image(self):
#     #     import os
#     #     import matplotlib.pyplot as plt
#     #     matplotlib.use('TkAgg')
#     #
#     #     os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"
#     #     # load saved model
#     #     model = load_model('Model_lung.h5')
#     #
#     #     img_path = self.filePathLabel.text()
#     #     img = image.load_img(img_path, target_size=(224, 224))
#     #     x = image.img_to_array(img)
#     #     x = np.expand_dims(x, axis=0)
#     #     x = preprocess_input(x)
#     #     preds = model.predict(x)
#     #     print(preds)
#     #     class_labels = ['Stage_1', 'Stage_3', 'Normal', 'Stage_2']
#     #     pred = np.argmax(preds, axis=-1)
#     #     print(pred)
#     #     print(class_labels[pred[0]])
#     #
#     #     plt.title(class_labels[pred[0]])
#     #     plt.imshow(img)
#     #     plt.show()
#
#     def processing_image(self):
#         import os
#         import matplotlib.pyplot as plt
#
#         os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"
#         # load saved model
#         model = load_model('Model_lung.h5')
#
#         img_path = self.filePathLabel.text()
#         img = image.load_img(img_path, target_size=(224, 224))
#         x = image.img_to_array(img)
#         x = np.expand_dims(x, axis=0)
#         x = preprocess_input(x)
#         preds = model.predict(x)
#         print(preds)
#         class_labels = ['Stage_1- Chronic obstructive pulmonary', 'Stage_3- Extremely COPD', 'Normal', 'Stage_2- Moderate COPD']
#         pred = np.argmax(preds, axis=-1)
#         print(pred)
#         print(class_labels[pred[0]])
#
#         plt.title(class_labels[pred[0]])
#         plt.imshow(img)
#         plt.axis('off')
#         plt.show()
#
#         # Read the original image using OpenCV
#         orig_img = cv.imread(img_path)
#         orig_img = cv.cvtColor(orig_img, cv.COLOR_BGR2RGB)  # Convert BGR to RGB
#
#         # Convert to grayscale
#         gray_img = cv.cvtColor(orig_img, cv.COLOR_RGB2GRAY)
#
#         # Detect edges using Canny edge detection
#         edges = cv.Canny(gray_img, 100, 200)
#
#         # Plot the images
#         plt.figure(figsize=(12, 4))
#
#         # Original Image
#         plt.subplot(1, 3, 1)
#         plt.imshow(orig_img)
#         plt.title("Original Image")
#         plt.axis("off")
#
#         # Grayscale Image
#         plt.subplot(1, 3, 2)
#         plt.imshow(gray_img, cmap='gray')
#         plt.title("Grayscale Image")
#         plt.axis("off")
#
#         # Edge Detection Image
#         plt.subplot(1, 3, 3)
#         plt.imshow(edges, cmap='gray')
#         plt.title("Edge Detection")
#         plt.axis("off")
#
#         # Show the classification result
#         plt.suptitle(f"Prediction: {class_labels[pred[0]]}")
#         plt.show()
#
# if __name__ == "__main__":
#     import sys
#     app = QtWidgets.QApplication(sys.argv)
#     Form3 = QtWidgets.QWidget()
#     ui = Ui_Form3()
#     ui.setupUi(Form3)
#     Form3.show()
#     sys.exit(app.exec_())


from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtWidgets import QFileDialog
import tensorflow as tf
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
from tensorflow.keras.applications.vgg16 import preprocess_input
import numpy as np
import cv2
import matplotlib.pyplot as plt
import os

class Ui_Form3(object):
    def setupUi(self, Form3):
        Form3.setObjectName("Form3")
        Form3.resize(934, 742)

        self.label = QtWidgets.QLabel(Form3)
        self.label.setGeometry(QtCore.QRect(0, 0, 934, 742))
        self.label.setPixmap(QtGui.QPixmap("C:/lung_disease/front end images/33.jpg"))
        self.label.setScaledContents(True)
        self.label.setObjectName("label")

        self.label_3 = QtWidgets.QLabel(Form3)
        self.label_3.setGeometry(QtCore.QRect(290, 40, 431, 41))
        font = QtGui.QFont()
        font.setPointSize(32)
        font.setBold(True)
        self.label_3.setFont(font)
        self.label_3.setStyleSheet("color: rgb(255, 255, 255);")
        self.label_3.setText("LUNG CANCER")

        self.label_4 = QtWidgets.QLabel(Form3)
        self.label_4.setGeometry(QtCore.QRect(60, 230, 281, 41))
        font.setPointSize(20)
        self.label_4.setFont(font)
        self.label_4.setStyleSheet("color: rgb(255, 255, 255);")
        self.label_4.setText("Selected Image:")

        self.selectFileButton = QtWidgets.QPushButton(Form3)
        self.selectFileButton.setGeometry(QtCore.QRect(360, 360, 201, 51))
        self.selectFileButton.setStyleSheet("background-color: rgb(179, 0, 89); color: white; font: 16pt 'Times New Roman';")
        self.selectFileButton.setText("Select Image")
        self.selectFileButton.clicked.connect(self.select_image)

        self.filePathLabel = QtWidgets.QLabel(Form3)
        self.filePathLabel.setGeometry(QtCore.QRect(450, 230, 441, 51))
        self.filePathLabel.setStyleSheet("background-color: white; color: black; font: 24pt 'Times New Roman';")

        self.nextButton = QtWidgets.QPushButton(Form3)
        self.nextButton.setGeometry(QtCore.QRect(360, 420, 311, 61))
        font.setPointSize(21)
        self.nextButton.setFont(font)
        self.nextButton.setStyleSheet("background-color: rgb(179, 0, 89); border-radius: 20px;")
        self.nextButton.setText("OK")
        self.nextButton.clicked.connect(self.processing_image)

    def select_image(self):
        file_name, _ = QFileDialog.getOpenFileName(None, "Select Image", "", "Images (*.png *.jpg *.jpeg *.bmp *.gif);;All Files (*)")
        if file_name:
            self.filePathLabel.setText(file_name)

    def processing_image(self):
        os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"
        img_path = self.filePathLabel.text()
        if not img_path:
            print("No image selected.")
            return

        # 1. Load model
        model = load_model('Model_lung.h5')

        # 2. Classification
        img_keras = image.load_img(img_path, target_size=(224, 224))
        x = image.img_to_array(img_keras)
        x = np.expand_dims(x, axis=0)
        x = preprocess_input(x)
        preds = model.predict(x)
        class_labels = ['Stage_1- Chronic obstructive pulmonary',
                        'Stage_3- Extremely COPD',
                        'Normal',
                        'Stage_2- Moderate COPD']
        pred = np.argmax(preds, axis=-1)
        predicted_label = class_labels[pred[0]]
        print(f"Prediction: {predicted_label}")

        # 3. Load with OpenCV for processing
        img_cv = cv2.imread(img_path)
        if img_cv is None:
            print("Failed to load image with OpenCV.")
            return
        img_resized = cv2.resize(img_cv, (224, 224))

        # 4. Edge Detection
        gray = cv2.cvtColor(img_resized, cv2.COLOR_BGR2GRAY)
        edges = cv2.Canny(gray, 100, 200)

        # 5. K-Means Clustering
        Z = img_resized.reshape((-1, 3))
        Z = np.float32(Z)
        K = 4
        criteria = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 10, 1.0)
        _, label, center = cv2.kmeans(Z, K, None, criteria, 10, cv2.KMEANS_RANDOM_CENTERS)
        center = np.uint8(center)
        res = center[label.flatten()]
        clustered_image = res.reshape((img_resized.shape))

        # 6. Show all results in reordered layout
        plt.figure(figsize=(16, 6))

        plt.subplot(1, 3, 1)
        plt.imshow(cv2.cvtColor(clustered_image, cv2.COLOR_BGR2RGB))
        plt.title(" Clustering")
        plt.axis('off')

        plt.subplot(1, 3, 2)
        plt.imshow(edges, cmap='gray')
        plt.title("Canny Edge Detection")
        plt.axis('off')

        plt.subplot(1, 3, 3)
        plt.imshow(cv2.cvtColor(img_resized, cv2.COLOR_BGR2RGB))
        plt.title(f"Prediction: {predicted_label}")
        plt.axis('off')

        plt.tight_layout()
        plt.show()


if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    Form3 = QtWidgets.QWidget()
    ui = Ui_Form3()
    ui.setupUi(Form3)
    Form3.show()
    sys.exit(app.exec_())


