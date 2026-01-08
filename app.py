import streamlit as st
import pickle

# Load the trained model
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

st.title("Student Pass Prediction")

# User input
hours = st.number_input("Enter hours studied:", min_value=0, max_value=24)

# Prediction
if st.button("Predict"):
    pred = model.predict([[hours]])
    result = "Pass" if pred[0] == 1 else "Fail"
    st.success(f"The student will likely: {result}")
