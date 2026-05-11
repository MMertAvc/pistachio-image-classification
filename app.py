import streamlit as st
from tensorflow.keras.models import load_model
from PIL import Image
import numpy as np

# Load your trained model
try:
    model = load_model('pistachiomodel.h5')
    st.success("Model loaded successfully!")
except Exception as e:
    st.error(f"Error loading the model: {e}")
    st.stop()

# Define a function to preprocess the image
def process_image(img):
    try:
        img = img.resize((170, 170))  # Resize to match the input shape of the model
        img = np.array(img).astype('float32') / 255.0  # Normalize the image
        img = np.expand_dims(img, axis=0)  # Add batch dimension
        return img
    except Exception as e:
        st.error(f"Error during image preprocessing: {e}")
        return None

# Streamlit app title
st.title("Pistachio Class Classification")
st.write("Upload a Pistachio Image")

# Upload the file
file = st.file_uploader("Select an Image", type=['jpg', 'jpeg', 'png'])

if file is not None:
    try:
        img = Image.open(file)
        st.image(img, caption='Uploaded Image', use_column_width=True)

        # Preprocess the image
        image = process_image(img)
        if image is None:
            st.stop()

        # Make predictions
        prediction = model.predict(image)
        predicted_class = np.argmax(prediction)

        # Class labels
        class_names = ['Kirmizi_Pistachio', 'Siirt_Pistachio']  # Ensure these match your model's output
        st.write("Predicted Class:")
        st.write(class_names[predicted_class])
    except Exception as e:
        st.error(f"Error during prediction: {e}")

