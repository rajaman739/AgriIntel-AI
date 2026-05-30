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

    probs = model.predict_proba(sample)[0]

    top3_idx = probs.argsort()[-3:][::-1]

    st.success("🌱 Top Crop Recommendations")

    for idx in top3_idx:
        crop = encoder.inverse_transform([idx])[0]
        confidence = probs[idx] * 100
        st.write(f"**{crop.title()}** - {confidence:.2f}%")