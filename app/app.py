import streamlit as st
import pickle
import numpy as np

# ===== LOAD MODEL =====
model = pickle.load(open("models/car_model.pkl", "rb"))

st.set_page_config(page_title="Dự đoán giá xe", layout="centered")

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

/* Input */
.stNumberInput input {
    background-color: #262730;
    color: white;
    border-radius: 8px;
}

/* Button */
.stButton>button {
    background-color: #00ADB5;
    color: white;
    border-radius: 12px;
    height: 3em;
    width: 100%;
    font-size: 16px;
    font-weight: bold;
}

/* Result box */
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
st.title("🚗 Hệ thống dự đoán giá xe")
st.caption("Ứng dụng trí tuệ nhân tạo (Machine Learning)")

st.divider()

# ===== INPUT LAYOUT =====
col1, col2 = st.columns(2)

with col1:
    symboling = st.number_input(
        "Chỉ số đánh giá xe (Symboling)",
        value=0,
        help="Chỉ số rủi ro của xe (-3 đến +3)"
    )

    horsepower = st.number_input(
        "Công suất động cơ (Mã lực)",
        value=100,
        help="Sức mạnh của động cơ (HP)"
    )

    enginesize = st.number_input(
        "Dung tích động cơ",
        value=120,
        help="Kích thước động cơ (cc)"
    )

with col2:
    citympg = st.number_input(
        "Tiêu hao trong thành phố (City MPG)",
        value=25,
        help="Số dặm/lít trong nội đô"
    )

    highwaympg = st.number_input(
        "Tiêu hao đường cao tốc (Highway MPG)",
        value=30,
        help="Số dặm/lít trên cao tốc"
    )

st.divider()

# ===== PREDICT =====
if st.button("🚀 Dự đoán giá xe"):
    features = np.array([[symboling, horsepower, enginesize, citympg, highwaympg]])
    
    prediction = model.predict(features)
    price_usd = int(prediction[0])
    price_vnd = price_usd * 24000

    st.markdown(
        f"""
        <div class="result-box">
            💰 Giá dự đoán: {price_usd:,} USD <br>
            🇻🇳 (~ {price_vnd:,} VNĐ)
        </div>
        """,
        unsafe_allow_html=True
    )