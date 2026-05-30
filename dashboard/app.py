import streamlit as st
import pandas as pd
import joblib

# Load model and encoder
model = joblib.load("../models/crop_recommendation_model.pkl")
encoder = joblib.load("../models/label_encoder.pkl")

st.title("🌾 AgriIntel AI")
st.subheader("Smart Crop Recommendation System")

# User Inputs
N = st.number_input("Nitrogen (N)", min_value=0)
P = st.number_input("Phosphorus (P)", min_value=0)
K = st.number_input("Potassium (K)", min_value=0)

temperature = st.number_input("Temperature (°C)", value=25.0)
humidity = st.number_input("Humidity (%)", value=50.0)
ph = st.number_input("Soil pH", value=6.5)
rainfall = st.number_input("Rainfall (mm)", value=100.0)

if st.button("Predict Crop"):

    sample = pd.DataFrame([{
        "N": N,
        "P": P,
        "K": K,
        "temperature": temperature,
        "humidity": humidity,
        "ph": ph,
        "rainfall": rainfall
    }])

    prediction = model.predict(sample)

    crop = encoder.inverse_transform(prediction)

    st.success(f"🌱 Recommended Crop: {crop[0].title()}")