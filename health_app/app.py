import streamlit as st
import pickle
import numpy as np

# ------------------ Page Config ------------------
st.set_page_config(
    page_title="Health Risk Prediction",
    page_icon="❤️",
    layout="centered"
)

# ------------------ Custom CSS ------------------
st.markdown("""
<style>
/* Full black background */
.stApp {
    background-color: #000000;
}

/* All text white */
h1, h2, h3, h4, h5, h6, p, label {
    color: white !important;
}

/* Slider spacing */
div[data-testid="stSlider"] {
    padding: 18px 0px;
}

/* Slider value number — WHITE & BOLD */
span[data-testid="stThumbValue"] {
    color: white !important;
    font-weight: 800;
    font-size: 15px;
    background: transparent !important; /* no box */
    top: -30px !important;              /* position above slider */
    z-index: 9999;
}

/* Button */
.stButton button {
    background-color: #e63946;
    color: white;
    font-size: 18px;
    font-weight: bold;
    border-radius: 10px;
    height: 50px;
}
</style>
""", unsafe_allow_html=True)



# ------------------ Load Model ------------------
model = pickle.load(open("model/model.pkl", "rb"))
scaler = pickle.load(open("model/scaler.pkl", "rb"))

# ------------------ Title ------------------
st.markdown(
    "<h1 style='text-align:center; color:#e63946;'>❤️ Health Risk Prediction System</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<p style='text-align:center; font-size:16px;'>Enter your health details to check your risk level</p>",
    unsafe_allow_html=True
)

st.divider()

# ------------------ Inputs (Each in its own row) ------------------
st.subheader("🧾 Enter Health Details")

age = st.slider("👤 Age", 1, 80, 30)
bmi = st.slider("⚖️ Body Mass Index (BMI)", 15.0, 40.0, 22.0)
glucose = st.slider("🍬 Glucose Level", 70, 200, 100)
bp = st.slider("💓 Blood Pressure", 60, 120, 80)

st.divider()

# ------------------ Prediction ------------------
if st.button("🔍 Check Health Risk", use_container_width=True):

    data = np.array([[age, bmi, glucose, bp]])
    scaled = scaler.transform(data)

    pred = model.predict(scaled)[0]
    prob = model.predict_proba(scaled).max() * 100

    st.subheader("📊 Prediction Result")

    if pred == 1:
        st.error(f"⚠️ **High Health Risk**\n\nConfidence: **{prob:.2f}%**")
    else:
        st.success(f"✅ **Low Health Risk**\n\nConfidence: **{prob:.2f}%**")
