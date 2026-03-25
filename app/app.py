import streamlit as st
import pickle
import numpy as np

# load model
model = pickle.load(open("models/car_model.pkl", "rb"))

st.set_page_config(page_title="Car Price Prediction", layout="centered")

# ===== CSS =====
st.markdown("""
<style>
.stApp {
    background-color: #0E1117;
}

h1, h2, h3, h4 {
    color: #FFFFFF;
}

label {
    color: #EEEEEE !important;
    font-weight: 500;
}

.stNumberInput input {
    background-color: #262730;
    color: white;
    border-radius: 8px;
}

.stButton>button {
    background-color: #00ADB5;
    color: white;
    border-radius: 12px;
    height: 3em;
    width: 100%;
    font-size: 16px;
    font-weight: bold;
}

.result-box {
    background-color: #222831;
    padding: 20px;
    border-radius: 12px;
    text-align: center;
    margin-top: 20px;
    color: #00FFAB;
    font-size: 22px;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

# ===== HEADER =====
st.title("🚗 Car Price Prediction System")
st.caption("AI-based system using Machine Learning")

st.divider()

# ===== INPUT LAYOUT =====
col1, col2 = st.columns(2)

with col1:
    symboling = st.number_input("Symboling", value=0)
    horsepower = st.number_input("Horsepower", value=100)
    enginesize = st.number_input("Engine Size", value=120)

with col2:
    citympg = st.number_input("City MPG", value=25)
    highwaympg = st.number_input("Highway MPG", value=30)

st.divider()

# ===== PREDICT =====
if st.button("🚀 Predict Price"):
    features = np.array([[symboling, horsepower, enginesize, citympg, highwaympg]])
    prediction = model.predict(features)

    st.markdown(
        f'<div class="result-box">💰 Predicted Price: {int(prediction[0]):,} USD</div>',
        unsafe_allow_html=True
    )