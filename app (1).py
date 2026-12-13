
import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load('student_model.joblib')

# Page title
st.title("Student Result Prediction App")

st.write("Predict whether a student will PASS or FAIL")

# Input sliders
study_hours = st.slider(
    "Study Hours",
    min_value=1,
    max_value=10,
    value=5
)

attendance = st.slider(
    "Attendance (%)",
    min_value=0,
    max_value=100,
    value=60
)

# Prediction button
if st.button("Predict Result"):

    input_data = pd.DataFrame({
        'Study_Hours': [study_hours],
        'Attendance': [attendance]
    })

    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.success("Student Result: PASS")
    else:
        st.error("Student Result: FAIL")
