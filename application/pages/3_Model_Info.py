import streamlit as st
import pandas as pd
import numpy as np

from utils.model_loader import load_model
from utils.visualize import LABELS
from utils.theme import apply_theme

st.set_page_config(page_title="Model Info — CIFAR-10", page_icon=":camera:", layout="wide")

apply_theme()

st.title("Model Info")

# Load model (cached)
try:
    model = load_model()
except Exception as e:
    st.error(f"Model failed to load: {e}")
    st.stop()

tab_arch, tab_config, tab_samples = st.tabs(
    ["Architecture", "Training Config", "Sample Predictions"]
)

# ── Tab 1: Architecture ──────────────────────────────────────────────
with tab_arch:
    st.subheader("Layer-by-Layer Architecture")

    rows = []
    for layer in model.layers:
        try:
            out_shape = str(layer.output_shape)
        except AttributeError:
            try:
                out_shape = str(layer.output.shape)
            except AttributeError:
                out_shape = "N/A"

        rows.append({
            "Layer": layer.name,
            "Type": type(layer).__name__,
            "Output Shape": out_shape,
            "Parameters": f"{layer.count_params():,}",
        })

    st.dataframe(pd.DataFrame(rows), use_container_width=True)

    # Summary metrics
    total_params = model.count_params()
    trainable = sum(
        np.prod(w.shape) for w in model.trainable_weights
    )
    non_trainable = total_params - trainable

    m1, m2, m3 = st.columns(3)
    m1.metric("Total Parameters", f"{total_params:,}")
    m2.metric("Trainable", f"{int(trainable):,}")
    m3.metric("Non-Trainable", f"{int(non_trainable):,}")

# ── Tab 2: Training Config ───────────────────────────────────────────
with tab_config:
    st.subheader("Training Hyperparameters")

    config_data = {
        "Hyperparameter": [
            "Optimizer",
            "Loss function",
            "Batch size",
            "Max epochs",
            "Augmentation — flip",
            "Augmentation — rotation",
            "Augmentation — translation",
            "Dropout (block 1/2/3)",
            "Dense dropout",
            "Input shape",
        ],
        "Value": [
            "Adam (lr = 0.001)",
            "Categorical cross-entropy",
            "64",
            "50 (early stopping patience = 8)",
            "RandomFlip('horizontal')",
            "RandomRotation(0.05)",
            "RandomTranslation(0.1, 0.1)",
            "0.25 / 0.30 / 0.40",
            "0.50",
            "32 × 32 × 3",
        ],
    }

    st.table(pd.DataFrame(config_data))

# ── Tab 3: Sample Predictions ────────────────────────────────────────
with tab_samples:
    st.subheader("Sample Predictions from CIFAR-10 Test Set")
    st.caption("Loading 10 sample images (one per class) from the CIFAR-10 test set...")

    try:
        from keras.datasets import cifar10
        (_, _), (x_test, y_test) = cifar10.load_data()

        # Pick one sample per class
        sample_indices = []
        for class_idx in range(10):
            matches = np.where(y_test.flatten() == class_idx)[0]
            sample_indices.append(matches[0])

        # Display in a 2x5 grid
        row1_cols = st.columns(5)
        row2_cols = st.columns(5)
        all_cols = row1_cols + row2_cols

        for i, idx in enumerate(sample_indices):
            img = x_test[idx]
            true_label = LABELS[int(y_test[idx])]

            # Predict
            img_input = img.astype("float32") / 255.0
            img_input = np.expand_dims(img_input, axis=0)
            preds = model.predict(img_input, verbose=0)
            pred_label = LABELS[int(np.argmax(preds[0]))]
            conf = float(preds[0][np.argmax(preds[0])]) * 100

            with all_cols[i]:
                st.image(img, width=100, caption=f"True: {true_label}")
                if pred_label == true_label:
                    st.success(f"✓ {pred_label} ({conf:.1f}%)")
                else:
                    st.error(f"✗ {pred_label} ({conf:.1f}%)")

    except Exception as e:
        st.warning(f"Could not load CIFAR-10 test set: {e}")
        st.info("Sample predictions require the CIFAR-10 dataset to be downloadable.")
