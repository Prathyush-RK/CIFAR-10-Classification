import streamlit as st
from tensorflow import keras


@st.cache_resource
def load_model():
    """Load the pre-trained CIFAR-10 CNN model.

    Uses @st.cache_resource to load exactly once across all users/sessions.
    This prevents the ~15 MB model from reloading on every Streamlit rerun.
    """
    return keras.models.load_model("cifar10_cnn.keras")
