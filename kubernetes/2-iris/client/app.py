import os

import requests
import streamlit as st

API_URL = os.getenv("API_URL", "http://localhost:8000")

st.set_page_config(page_title="Iris Predictor", page_icon="🌸")
st.title("Iris Flower Predictor 🌸")
st.markdown("Predict the species of an Iris flower based on its measurements.")

# Sidebar: show backend version
with st.sidebar:
    st.header("Backend info")
    try:
        resp = requests.get(f"{API_URL}/version", timeout=3)
        if resp.status_code == 200:
            info = resp.json()
            st.success(f"Version: **{info.get('version')}**")
            st.info(f"Model: {info.get('model', 'N/A')}")
        else:
            st.warning("Backend unreachable")
    except Exception:
        st.error("Cannot connect to backend")

# Input sliders
col1, col2 = st.columns(2)
with col1:
    sepal_length = st.slider("Sepal Length (cm)", 4.0, 8.0, 5.1, 0.1)
    sepal_width = st.slider("Sepal Width (cm)", 2.0, 4.5, 3.5, 0.1)
with col2:
    petal_length = st.slider("Petal Length (cm)", 1.0, 7.0, 1.4, 0.1)
    petal_width = st.slider("Petal Width (cm)", 0.1, 2.5, 0.2, 0.1)

if st.button("🔮 Predict", use_container_width=True):
    try:
        response = requests.post(
            f"{API_URL}/predict",
            json={
                "sepal_length": sepal_length,
                "sepal_width": sepal_width,
                "petal_length": petal_length,
                "petal_width": petal_width,
            },
            timeout=5,
        )
        if response.status_code == 200:
            result = response.json()
            st.success(f"🌺 Predicted species: **{result['species']}**")
            st.metric("Confidence", f"{result['confidence'] * 100:.1f}%")
            st.caption(f"Model: {result.get('model_type')} v{result.get('model_version')}")
        else:
            st.error(f"API error: {response.status_code}")
    except Exception as e:
        st.error(f"Could not connect to backend: {e}")
