import streamlit as st

st.set_page_config(page_title="Dynamic Cab Pricing", page_icon="🚕", layout="wide")
st.title("🚕 Dynamic Cab Pricing Predictor")
st.write("Estimate a cab fare using a machine-learning model.")
st.warning("Frontend prototype: the trained pipeline has not been connected yet, so this app does not produce real fare predictions.")
st.divider()
st.subheader("Ride details")
left, right = st.columns(2)
with left:
    distance = st.number_input("Trip distance (miles)", min_value=0.1, value=2.0, step=0.1)
    cab_type = st.selectbox("Cab provider", ["Lyft", "Uber"])
    source = st.text_input("Pickup location")
with right:
    destination = st.text_input("Drop-off location")
    surge_multiplier = st.number_input("Surge multiplier", min_value=1.0, value=1.0, step=0.25)
    ride_name = st.text_input("Ride category / product name")
if st.button("Estimate cab fare", type="primary"):
    st.info("Inputs captured. Connect cab_price_pipeline.joblib and match the exact training features before enabling predictions.")
