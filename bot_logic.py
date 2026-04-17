import tf_keras as keras  
import PIL as PIL
from tf_keras.models import load_model  
from PIL import Image, ImageOps  
import numpy as np

def detect_cat(path):
    image = PIL.Image.open(path)

    # Disabling scientific notation for clarity
    np.set_printoptions(suppress=True)

    # Loaing the model
    model = load_model("keras_model.h5", compile=False)

    # Loaing the labels
    class_names = open("labels.txt", "r").readlines()

    # Creating the array of the right shape to feed into the keras model
    # The 'length', or number of images you can put into the array is
    # determined by the first position in the shape tuple (in this case, 1)
    data = np.ndarray(shape=(1, 224, 224, 3), dtype=np.float32)

    # Replace this with the path to your image
    image = image.convert("RGB")

    # Resizing the image to be at least 224x224px and then cropping it from the center
    size = (224, 224)
    image = ImageOps.fit(image, size, Image.Resampling.LANCZOS)

    # Turning the image into a NumPy array
    image_array = np.asarray(image)

    # Normalizing the image
    normalized_image_array = (image_array.astype(np.float32) / 127.5) - 1

    # Loading the image into the array
    data[0] = normalized_image_array

    # Predicting the model
    prediction = model.predict(data)
    index = np.argmax(prediction)
    class_name = class_names[index]
    confidence_score = prediction[0][index]

    # Print prediction and confidence score
    print("Class:", class_name[2:], end="")
    print("Confidence Score:", confidence_score)
    return class_name[2:-1]
