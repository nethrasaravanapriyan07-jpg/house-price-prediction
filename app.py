import streamlit as st
import pandas as pd
import joblib

st.title("House Price Prediction")

model = joblib.load("house_model.pkl")

area = st.number_input("Area (sq ft)", 500, 3500, 1500)
bedrooms = st.slider("Bedrooms", 1, 5, 3)
bathrooms = st.slider("Bathrooms", 1, 3, 2)
age = st.slider("Age of house (years)", 0, 30, 5)

if st.button("Predict Price"):
    data = pd.DataFrame([[area, bedrooms, bathrooms, age]],
        columns=["area", "bedrooms", "bathrooms", "age"])
    price = model.predict(data)[0]
    st.success(f"Predicted Price: ₹{price:,.0f}")