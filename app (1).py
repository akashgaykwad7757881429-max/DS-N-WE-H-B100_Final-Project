import streamlit as st
from tensorflow.keras.models import load_model
from PIL import Image
import numpy as np

model = load_model("traffic_sign_model.h5")

st.title("Traffic Sign Recognition System")

uploaded_file = st.file_uploader("Upload Traffic Sign Image", type=["jpg", "png", "jpeg"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image", width=200)

    image = image.resize((30,30))
    img_array = np.array(image)
    img_array = np.expand_dims(img_array, axis=0)

    prediction = model.predict(img_array)

    st.success(f"Predicted Class: {np.argmax(prediction)}")