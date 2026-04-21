import streamlit as st
import numpy as np
import pandas as pd
from PIL import Image
import plotly.express as px

from utils.model_loader import load_model
from utils.preprocess import preprocess_image
from utils.visualize import LABELS
from utils.theme import apply_theme

st.set_page_config(page_title="Batch Predict — CIFAR-10", page_icon=":camera:", layout="wide")

apply_theme()

st.title("Batch Predict")

# Load model (cached)
try:
    model = load_model()
except Exception as e:
    st.error(f"Model failed to load: {e}")
    st.stop()

# Multi-file uploader
uploaded_files = st.file_uploader(
    "Upload images (JPG, JPEG, or PNG)",
    type=["jpg", "jpeg", "png"],
    accept_multiple_files=True
)

if uploaded_files:
    st.info(f"**{len(uploaded_files)}** image(s) selected.")

    if st.button("🚀 Run Predictions", type="primary"):
        results = []
        progress_bar = st.progress(0)
        status_text = st.empty()

        for i, file in enumerate(uploaded_files):
            status_text.text(f"Processing: {file.name}")
            try:
                pil_image = Image.open(file)
                processed = preprocess_image(pil_image)
                preds = model.predict(processed, verbose=0)

                predicted_index = int(np.argmax(preds[0]))
                predicted_label = LABELS[predicted_index]
                confidence = float(preds[0][predicted_index]) * 100

                # Top-3 classes
                top3_indices = np.argsort(preds[0])[::-1][:3]
                top3_labels = ", ".join([LABELS[idx] for idx in top3_indices])

                results.append({
                    "filename": file.name,
                    "predicted_class": predicted_label,
                    "confidence_%": round(confidence, 1),
                    "top3_classes": top3_labels,
                })
            except Exception as exc:
                results.append({
                    "filename": file.name,
                    "predicted_class": "ERROR",
                    "confidence_%": 0.0,
                    "top3_classes": str(exc),
                })

            progress_bar.progress((i + 1) / len(uploaded_files))

        status_text.text("Done!")
        df = pd.DataFrame(results)
        st.session_state["batch_results"] = df

# Display persisted results (survives download-button reruns)
if "batch_results" in st.session_state:
    df = st.session_state["batch_results"]

    st.subheader("Results")
    st.dataframe(df, use_container_width=True)

    # Summary statistics
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Images", len(df))
    col2.metric("Most Common Class",
                df["predicted_class"].mode()[0] if len(df) > 0 else "N/A")
    col3.metric("Avg Confidence", f"{df['confidence_%'].mean():.1f}%")

    # Class frequency chart
    freq_df = df["predicted_class"].value_counts().reset_index()
    freq_df.columns = ["Class", "Count"]
    fig = px.bar(freq_df, x="Class", y="Count", 
                 color_discrete_sequence=['#c96442'])
    fig.update_layout(showlegend=False, height=300)
    st.plotly_chart(fig, use_container_width=True)

    # Download CSV
    csv_bytes = df.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="📥 Download predictions.csv",
        data=csv_bytes,
        file_name="predictions.csv",
        mime="text/csv"
    )
