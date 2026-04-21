import streamlit as st
import numpy as np
from PIL import Image

from utils.model_loader import load_model
from utils.preprocess import preprocess_image
from utils.visualize import confidence_chart, LABELS
from utils.theme import apply_theme

st.set_page_config(page_title="Classify — CIFAR-10", page_icon=":camera:", layout="wide")

apply_theme()

st.title("Classify an Image")

# Load model (cached)
try:
    model = load_model()
except Exception as e:
    st.error(f"Model failed to load: {e}")
    st.stop()

# File uploader
uploaded_file = st.file_uploader(
    "Upload an image (JPG, JPEG, or PNG)",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:
    # Two-column layout
    col_left, col_right = st.columns([1, 1.4])

    try:
        pil_image = Image.open(uploaded_file)
    except Exception:
        st.error("Could not open the uploaded file as an image. Please try a different file.")
        st.stop()

    with col_left:
        st.image(pil_image, caption=uploaded_file.name, width=280)

    with col_right:
        with st.spinner("Running prediction..."):
            processed = preprocess_image(pil_image)
            predictions = model.predict(processed)

        predicted_index = int(np.argmax(predictions[0]))
        predicted_label = LABELS[predicted_index]
        confidence = float(predictions[0][predicted_index]) * 100

        st.metric(label="Predicted Class", value=predicted_label.capitalize(), delta=f"{confidence:.1f}%")
        st.plotly_chart(confidence_chart(predictions), use_container_width=True)

    # Collapsible raw probabilities
    with st.expander("Raw probability array"):
        st.write(predictions[0])
else:
    st.warning("Please upload an image to classify.")
