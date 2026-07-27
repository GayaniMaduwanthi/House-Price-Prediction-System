import streamlit as st
import pickle
import numpy as np

# Load the saved model
model = pickle.load(open('model.pkl', 'rb'))

# Title of the Web App
st.title(" House Price Prediction System")
st.write("Enter house details to predict the estimated price.")

# Input fields
size = st.number_input("House Size (sq ft):", min_value=500, max_value=10000, value=1500, step=50)
bedrooms = st.number_index = st.slider("Number of Bedrooms:", min_value=1, max_value=10, value=3)
bathrooms = st.slider("Number of Bathrooms:", min_value=1, max_value=10, value=2)

# Predict button
if st.button("Predict Price"):
    # Arrange inputs for model
    features = np.array([[size, bedrooms, bathrooms]])
    
    # Make prediction
    prediction = model.predict(features)
    
    # Display output
    st.success(f" Estimated House Price: Rs.{prediction[0]:,.2f}")


st.sidebar.header(" Model Performance")
st.sidebar.success(" Model Accuracy (R² Score): 99.35%")

st.sidebar.markdown("---")
st.sidebar.header(" Student Details")
st.sidebar.write("**Name:** P. G. G. Maduwanthi")
st.sidebar.write("**Reg No:** GAM/IT/2023/F/0048")