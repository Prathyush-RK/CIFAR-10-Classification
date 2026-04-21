import streamlit as st
from utils.model_loader import load_model
from utils.theme import apply_theme

# st.set_page_config MUST be the very first Streamlit call
st.set_page_config(
    page_title="CIFAR-10 Classifier",
    page_icon=":camera:",
    layout="wide",
    initial_sidebar_state="expanded"
)

apply_theme()

with st.sidebar:
    st.title("CIFAR-10 Classifier")
    st.caption("CNN-based image classifier — 10 classes")
    st.divider()
    st.markdown("**Model status**")

    try:
        model = load_model()
        st.success("Model loaded ✓")
    except Exception as e:
        st.error(f"Model failed to load: {e}")

st.title("Welcome to the CIFAR-10 Image Classifier")
st.markdown(
    """
    This app uses a pre-trained Convolutional Neural Network (CNN) to classify
    images into one of **10 categories**:

    `airplane` · `automobile` · `bird` · `cat` · `deer` · `dog` · `frog` · `horse` · `ship` · `truck`

    **Navigate using the sidebar** to:
    - 🖼️ **Classify** — Upload a single image and get predictions
    - 📦 **Batch** — Upload multiple images and download results as CSV
    - 🧠 **Model Info** — Explore the CNN architecture and training details
    """
)
