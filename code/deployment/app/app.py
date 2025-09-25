
import streamlit as st
import requests
import os

st.set_page_config(page_title="Housing Price Predictor", page_icon="🏠", layout="centered")

API_URL = os.getenv("API_URL", "http://api:8000")

st.title("California Housing Price Predictor")

with st.sidebar:
    st.markdown("### API")
    st.write(API_URL)

st.markdown("Enter feature values to predict median house value:")

feature_names = [
    "MedInc", "HouseAge", "AveRooms", "AveBedrms",
    "Population", "AveOccup", "Latitude", "Longitude"
]

values = []
cols = st.columns(2)
for i, name in enumerate(feature_names):
    with cols[i % 2]:
        val = st.number_input(name, value=1.0 if i==0 else 0.0, step=0.1)
        values.append(val)

if st.button("Predict"):
    try:
        resp = requests.post(f"{API_URL}/predict", json={"features": values}, timeout=10)
        if resp.ok:
            pred = resp.json()["prediction"]
            st.success(f"Predicted median house value: {pred:.3f}")
        else:
            st.error(f"API error: {resp.status_code} - {resp.text}")
    except Exception as e:
        st.error(f"Request failed: {e}")
