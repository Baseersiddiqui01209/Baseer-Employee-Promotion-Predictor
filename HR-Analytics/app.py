import streamlit as st
import numpy as np
import joblib

st.set_page_config(page_title="Baseer Employee Promotion", page_icon="👔", layout="centered")

model = joblib.load("promotion_model.pkl")

st.markdown("""
    <style>
        .stApp {
            background-color: #1e3a2c;
            color: #e8f5e9;
        }
        h1, h2, h3, h4, h5, h6, p, label, div {
            color: #e8f5e9 !important;
        }
        .stSelectbox label, .stSlider label {
            color: #e8f5e9 !important;
        }
        .stSelectbox > div, .stSlider > div {
            background-color: #2e593f !important;
            color: #ffffff !important;
            border-radius: 5px;
        }
        .stButton>button {
            background-color: #388e3c;
            color: white;
            font-weight: bold;
            border-radius: 8px;
        }
        .stButton>button:hover {
            background-color: #2e7d32;
            color: white;
        }
        .stAlert {
            background-color: #2e593f !important;
        }
    </style>
""", unsafe_allow_html=True)

st.title("👔 Baseer Employee Promotion Predictor")
st.markdown("Enter employee details below to check if they are likely to be promoted.")

department_map = {
    "Analytics": 0, "Finance": 1, "HR": 2, "Legal": 3, "Operations": 4,
    "Procurement": 5, "R&D": 6, "Sales & Marketing": 7, "Technology": 8
}

education_map = {
    "Bachelor's": 0, "Master's & above": 1, "Below Secondary": 2
}

gender_map = {
    "Female": 0, "Male": 1
}

recruitment_channel_map = {
    "Other": 0, "Referred": 1, "Sourcing": 2
}

department_label = st.selectbox("Department", options=["Select an option"] + list(department_map.keys()))
region = st.slider("Region (0–33)", min_value=0, max_value=33, value=10)
education_label = st.selectbox("Education Level", options=["Select an option"] + list(education_map.keys()))
gender_label = st.selectbox("Gender", options=["Select an option"] + list(gender_map.keys()))
recruitment_label = st.selectbox("Recruitment Channel", options=["Select an option"] + list(recruitment_channel_map.keys()))
no_of_trainings = st.slider("No. of Trainings", 1, 10, 1)
age = st.slider("Age", 18, 60, 30)
previous_year_rating = st.slider("Previous Year Rating (1–5)", 1.0, 5.0, 3.0)
length_of_service = st.slider("Years of Service", 1, 35, 5)
kpi = st.selectbox("KPIs > 80%", options=["Select an option", "No", "Yes"])
awards_won = st.selectbox("Awards Won", options=["Select an option", "No", "Yes"])
avg_training_score = st.slider("Average Training Score", 39, 99, 60)

if st.button("Predict Promotion"):
    if "Select an option" in [department_label, education_label, gender_label, recruitment_label, kpi, awards_won]:
        st.error("Please fill in all fields before prediction.")
    else:
        department = department_map[department_label]
        education = education_map[education_label]
        gender = gender_map[gender_label]
        recruitment_channel = recruitment_channel_map[recruitment_label]
        kpi_encoded = 1 if kpi == "Yes" else 0
        awards_won_encoded = 1 if awards_won == "Yes" else 0

        input_data = np.array([[department, region, education, gender, recruitment_channel,
                                no_of_trainings, age, previous_year_rating, length_of_service,
                                kpi_encoded, awards_won_encoded, avg_training_score]])

        prediction = model.predict(input_data)[0]
        if prediction == 1:
            st.success("✅ This employee is **likely to be PROMOTED**! 🎉")
        else:
            st.warning("❌ This employee is **not likely to be promoted**.")
