import streamlit as st
import requests

st.title("Prédiction IRIS 🌸")

sepal_length = st.number_input("sepal_length")
sepal_width = st.number_input("sepal_width")
petal_length = st.number_input("petal_length")
petal_width = st.number_input("petal_width")

if st.button("Prédire"):
    data = {
        "sepal_length": sepal_length,
        "sepal_width": sepal_width,
        "petal_length": petal_length,
        "petal_width": petal_width
    }

    response = requests.post("http://server:8000/predict", json=data)
    
    result = response.json()

    st.subheader("🌸 Classe prédite")
    st.success(f"➡️ {result['prediction_name'].capitalize()}")
