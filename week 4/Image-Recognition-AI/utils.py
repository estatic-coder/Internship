import numpy as np
from tensorflow.keras.applications.mobilenet_v2 import preprocess_input
from PIL import Image

def preprocess_image(image: Image.Image) -> np.ndarray:
    """
    Prepares the PIL Image for MobileNetV2.
    1. Resizes to 224x224
    2. Converts to RGB (if not already)
    3. Converts to NumPy array
    4. Adds a batch dimension (shape: 1, 224, 224, 3)
    5. Normalizes using MobileNetV2's specific preprocess_input function
    """
    # 1. Resize
    image = image.resize((224, 224))
    
    # 2. Convert to RGB (in case of PNG with transparency/alpha channel)
    if image.mode != "RGB":
        image = image.convert("RGB")
        
    # 3. Convert to NumPy Array
    img_array = np.array(image)
    
    # 4. Add Batch Dimension
    img_array = np.expand_dims(img_array, axis=0)
    
    # 5. Normalize
    processed_image = preprocess_input(img_array)
    
    return processed_image
