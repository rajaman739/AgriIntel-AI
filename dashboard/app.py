import streamlit as st
import pandas as pd
import joblib

# Load model and encoder
model = joblib.load("../models/crop_recommendation_model.pkl")
encoder = joblib.load("../models/label_encoder.pkl")

# Crop descriptions
crop_info = {
    "rice": "Requires high rainfall and humid climate.",
    "maize": "Suitable for moderate temperature regions.",
    "chickpea": "Grows well in cool and dry climates.",
    "kidneybeans": "Requires well-drained fertile soil.",
    "pigeonpeas": "Drought-resistant legume crop.",
    "mothbeans": "Suitable for arid and semi-arid regions.",
    "mungbean": "Short-duration protein-rich pulse crop.",
    "blackgram": "Thrives in warm and humid conditions.",
    "lentil": "Cool season pulse crop rich in protein.",
    "pomegranate": "Fruit crop suitable for dry climates.",
    "banana": "Needs high temperature and humidity.",
    "mango": "Tropical fruit crop requiring warm climate.",
    "grapes": "Requires dry weather during fruiting.",
    "watermelon": "Prefers warm temperatures and sandy soil.",
    "muskmelon": "Grows best in hot and dry conditions.",
    "apple": "Suitable for temperate climates.",
    "orange": "Requires moderate temperature and irrigation.",
    "papaya": "Fast-growing tropical fruit crop.",
    "coconut": "Thrives in coastal and humid areas.",
    "cotton": "Requires warm climate and black soil.",
    "jute": "Needs high humidity and rainfall.",
    "coffee": "Grows well in shaded tropical regions."
}

# Page configuration
st.set_page_config(
    page_title="AgriIntel AI",
    page_icon="🌾",
    layout="centered"
)

# Header
st.title("🌾 AgriIntel AI")
st.subheader("Smart Crop Recommendation System")

st.markdown("---")

# Input Fields
nitrogen = st.number_input("Nitrogen (N)", min_value=0)
phosphorus = st.number_input("Phosphorus (P)", min_value=0)
potassium = st.number_input("Potassium (K)", min_value=0)

temperature = st.number_input(
    "Temperature (°C)",
    min_value=0.0,
    value=25.0
)

humidity = st.number_input(
    "Humidity (%)",
    min_value=0.0,
    value=50.0
)

ph = st.number_input(
    "Soil pH",
    min_value=0.0,
    value=6.5
)

rainfall = st.number_input(
    "Rainfall (mm)",
    min_value=0.0,
    value=100.0
)

# Prediction
if st.button("🔍 Predict Crop"):

    sample = pd.DataFrame([{
        "N": nitrogen,
        "P": phosphorus,
        "K": potassium,
        "temperature": temperature,
        "humidity": humidity,
        "ph": ph,
        "rainfall": rainfall
    }])

    probs = model.predict_proba(sample)[0]

    all_crops = []

    for idx, prob in enumerate(probs):
        crop = encoder.inverse_transform([idx])[0]
        confidence = prob * 100
        all_crops.append((crop, confidence))

    # Sort by confidence
    all_crops.sort(key=lambda x: x[1], reverse=True)

    # Best recommendation
    best_crop = all_crops[0]

    st.success(
        f"🌾 Recommended Crop: **{best_crop[0].title()}** "
        f"({best_crop[1]:.2f}% Confidence)"
    )

    # Crop description
    st.info(
        crop_info.get(
            best_crop[0].lower(),
            "No description available."
        )
    )

    st.markdown("---")

    # Top 5 recommendations
    top5 = all_crops[:5]

    st.subheader("🏆 Top 5 Crop Recommendations")

    for crop, conf in top5:
        st.write(f"🌾 {crop.title()} - {conf:.2f}%")
        st.progress(min(int(conf), 100))

    st.markdown("---")

    # Ranking table
    ranking_df = pd.DataFrame({
        "Rank": range(1, 6),
        "Crop": [crop.title() for crop, _ in top5],
        "Confidence (%)": [round(conf, 2) for _, conf in top5]
    })

    st.subheader("📊 Recommendation Ranking")

    st.dataframe(
        ranking_df,
        use_container_width=True,
        hide_index=True
    )

# Footer
st.markdown("---")
st.caption(
    "Model Accuracy: 99.3% | Random Forest Classifier | Supports 22 Crop Types"
)