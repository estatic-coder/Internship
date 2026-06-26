import streamlit as st
from PIL import Image
import model
import utils

# Set Page Config
st.set_page_config(page_title="Image Recognition AI", layout="wide", page_icon="🤖")

st.title("🤖 Image Recognition AI")
st.markdown("""
Welcome to the Image Recognition tool. Upload an image, and our AI (MobileNetV2) 
will tell you what it thinks is in the picture!
""")

st.markdown("---")

# 1. Load the Model
with st.spinner("Loading AI Model (MobileNetV2)... this takes a few seconds on first run."):
    mobilenet_model = model.load_model()

col1, col2 = st.columns(2)

with col1:
    st.subheader("Upload Image")
    # 2. Image Upload
    uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "png", "jpeg"])
    
    if uploaded_file is not None:
        try:
            # Display Image
            image = Image.open(uploaded_file)
            st.image(image, caption="Uploaded Image", use_container_width=True)
            
            # Predict Button
            if st.button("Predict 🚀", use_container_width=True):
                with col2:
                    st.subheader("Results")
                    with st.spinner("Analyzing Image..."):
                        
                        # 3. Preprocess Image
                        processed_img = utils.preprocess_image(image)
                        
                        # 4. Predict
                        predictions = model.predict_image(mobilenet_model, processed_img)
                        
                        # 5. Display Decode Predictions
                        top_prediction = predictions[0]
                        st.success(f"**Top Prediction:** {top_prediction[1].replace('_', ' ').title()}")
                        st.write(f"**Confidence:** {top_prediction[2]*100:.2f}%")
                        
                        st.progress(float(top_prediction[2]))
                        
                        st.markdown("### Top 5 Predictions:")
                        for i, (class_id, class_name, prob) in enumerate(predictions):
                            clean_name = class_name.replace('_', ' ').title()
                            percentage = prob * 100
                            
                            st.write(f"{i+1}. **{clean_name}** ({percentage:.2f}%)")
                            st.progress(float(prob))
                            
                    # Explain the Prediction
                    st.info("""
                    **Model Context:**
                    This prediction was made using **MobileNetV2**, a convolutional neural network 
                    trained on the **ImageNet** dataset, which contains over 14 million images categorized into 1,000 classes.
                    """)
        except Exception as e:
            st.error(f"Error reading image: {e}")
            
with st.sidebar:
    st.header("About")
    st.write("This app uses a pre-trained Deep Learning model (MobileNetV2) to classify images into 1,000 categories.")
    st.write("**Technologies Used:**")
    st.write("- Python")
    st.write("- TensorFlow / Keras")
    st.write("- Streamlit")
    st.write("- Pillow & NumPy")
