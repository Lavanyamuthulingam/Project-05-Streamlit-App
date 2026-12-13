
import streamlit as st
import pandas as pd
import joblib

model = joblib.load('student_model.joblib')

st.title("Student Result Prediction App")

st.write("Predict Student Pass or Fail")

study_hours = st.slider("Study Hours", 1, 10, 5)

attendance = st.slider("Attendance (%)", 0, 100, 60)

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
