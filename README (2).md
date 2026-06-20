Traffic Sign Recognition System

Project Overview

This project is a Traffic Sign Recognition System built using Deep Learning and Streamlit. The model can identify and classify traffic sign images uploaded by the user.

Features

- Upload traffic sign images
- Image preprocessing and resizing
- Traffic sign classification using CNN model
- Interactive Streamlit web application
- Real-time prediction results

Technologies Used

- Python
- TensorFlow / Keras
- NumPy
- Matplotlib
- PIL (Python Imaging Library)
- Streamlit

Project Structure

├── app.py
├── traffic_sign_model.h5
├── README.md
├── dataset/
└── images/

Exploratory Data Analysis (EDA)

- Dataset shape analysis
- Class distribution visualization
- Training and testing data inspection

Data Augmentation

The following augmentation techniques were applied:

- Rotation
- Zoom
- Width Shift
- Height Shift
- Shear Transformation

Model Training

- CNN (Convolutional Neural Network)
- Image Size: 30x30
- Train-Test Split Applied
- Model Saved as .h5 file

Streamlit Application

Run the application using:

streamlit run app.py

Results

The model successfully predicts traffic sign classes from uploaded images.

Author

Akash D. Gaikwad