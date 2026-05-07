import streamlit as st
import pandas as pd
from client import get_prediction

st.set_page_config(
    page_title="Bangalore House Price Predictor",
    layout="centered"
)

st.title("Bangalore House Price Predictor")
st.markdown("### Predict property prices instantly")


@st.cache_data
def load_locations():
    # In production, this should be an API call or a tiny locations.json file
    df = pd.read_csv("data/cleaned.csv")
    return sorted(df['location'].dropna().unique())


locations = load_locations()

with st.container():
    st.subheader("Enter Property Details")
    col1, col2 = st.columns(2)
    with col1:
        location = st.selectbox("Location", locations)
        bhk = st.number_input("BHK", min_value=1, max_value=10, value=2)
    with col2:
        bath = st.number_input("Bathrooms", min_value=1, max_value=10, value=2)
        sqft = st.number_input("Total Sqft", min_value=300.0, value=1000.0, step=50.0)

if st.button("Predict Price", use_container_width=True):
    input_data = {
        "location": location,
        "total_sqft": float(sqft),
        "bath": int(bath),
        "bhk": int(bhk)
    }

    with st.spinner("Predicting..."):
        result = get_prediction(input_data)

    if "prediction" in result:
        st.success(f"Estimated Price: ₹{result['prediction']:,.2f} Lakhs")
    else:
        st.error(result.get("error", "An unknown error occurred."))