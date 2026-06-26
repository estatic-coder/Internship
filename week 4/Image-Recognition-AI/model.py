from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.applications.mobilenet_v2 import decode_predictions
import streamlit as st
import numpy as np

@st.cache_resource
def load_model():
    """
    Loads the MobileNetV2 model.
    @st.cache_resource ensures this only runs once when the app starts,
    preventing the model from being reloaded on every user interaction.
    """
    model = MobileNetV2(weights='imagenet')
    return model

def predict_image(model, processed_image: np.ndarray):
    """
    Runs the preprocessed image through the model and decodes the predictions.
    Returns a list of tuples: (class_id, class_name, probability)
    """
    # 1. Predict (Outputs 1000 probabilities)
    predictions = model.predict(processed_image)
    
    # 2. Decode Predictions (Gets the top 5 by default)
    # decode_predictions returns a list of lists, we take the first element (the batch)
    decoded = decode_predictions(predictions, top=5)[0]
    
    return decoded
