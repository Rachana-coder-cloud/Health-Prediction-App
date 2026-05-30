import streamlit as st
import pandas as pd
from database import *
from predictor import predict_health
from email_validator import validate_email, EmailNotValidError
from datetime import date

# Page Configuration
st.set_page_config(
    page_title="Health Prediction App",
    page_icon="🩺",
    layout="wide"
)

# Create Database Table
create_table()

# Title
st.title("🩺 Health Prediction Application")

# Sidebar
st.sidebar.title("Health Prediction System")

st.sidebar.info(
    """
    This application predicts possible health risks
    based on patient blood test values.

    Features:
    ✔ CRUD Operations
    ✔ Health Prediction
    ✔ SQLite Database
    ✔ Input Validation
    ✔ Search Functionality
    """
)

# Menu
menu = ["Add Patient", "View Patients", "Update Patient"]
choice = st.sidebar.selectbox("Menu", menu)

# ADD PATIENT
if choice == "Add Patient":

    st.subheader("Enter Patient Details")

    full_name = st.text_input("Full Name")
    dob = st.date_input("Date of Birth")
    email = st.text_input("Email Address")

    glucose = st.number_input("Glucose", min_value=0.0)
    haemoglobin = st.number_input("Haemoglobin", min_value=0.0)
    cholesterol = st.number_input("Cholesterol", min_value=0.0)

    if st.button("Predict & Save"):

        # Validation
        if full_name.strip() == "":
            st.error("Full Name is required")

        elif dob > date.today():
            st.error("DOB cannot be a future date")

        else:
            try:
                validate_email(email)

                # Prediction
                remarks = predict_health(
                    glucose,
                    haemoglobin,
                    cholesterol
                )

                # Save to Database
                add_patient((
                    full_name,
                    str(dob),
                    email,
                    glucose,
                    haemoglobin,
                    cholesterol,
                    remarks
                ))

                st.success("Patient Saved Successfully")

                # Colored Prediction Messages
                if remarks == "Healthy":
                    st.success(f"Prediction: {remarks}")

                elif remarks == "Possible Anemia":
                    st.warning(f"Prediction: {remarks}")

                else:
                    st.error(f"Prediction: {remarks}")

            except EmailNotValidError:
                st.error("Invalid Email Address")
# VIEW PATIENTS
elif choice == "View Patients":

    st.subheader("Patient Records")

    data = get_patients()

    df = pd.DataFrame(data, columns=[
        "ID",
        "Full Name",
        "DOB",
        "Email",
        "Glucose",
        "Haemoglobin",
        "Cholesterol",
        "Remarks"
    ])

    # Search Functionality
    search_name = st.text_input("Search by Patient Name")

    if search_name:
        df = df[df["Full Name"].str.contains(search_name, case=False)]

    # Dashboard Metrics
    total_patients = len(df)

    healthy_count = len(df[df["Remarks"] == "Healthy"])

    risk_count = total_patients - healthy_count

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Patients", total_patients)
    col2.metric("Healthy", healthy_count)
    col3.metric("At Risk", risk_count)

    # Display Data
    st.dataframe(df, use_container_width=True)

    # Delete Section
    st.subheader("Delete Patient")

    patient_id = st.number_input(
        "Enter Patient ID",
        min_value=1,
        step=1
    )

    if st.button("Delete"):

        delete_patient(patient_id)

        st.success("Patient Deleted Successfully")
# UPDATE PATIENT
elif choice == "Update Patient":

    st.subheader("Update Patient Details")

    patient_id = st.number_input(
        "Enter Patient ID to Update",
        min_value=1,
        step=1
    )

    full_name = st.text_input("Full Name")
    dob = st.date_input("Date of Birth")
    email = st.text_input("Email Address")

    glucose = st.number_input("Glucose", min_value=0.0)
    haemoglobin = st.number_input("Haemoglobin", min_value=0.0)
    cholesterol = st.number_input("Cholesterol", min_value=0.0)

    if st.button("Update Patient"):

        if full_name.strip() == "":
            st.error("Full Name is required")

        elif dob > date.today():
            st.error("DOB cannot be future date")

        else:
            try:
                validate_email(email)

                remarks = predict_health(
                    glucose,
                    haemoglobin,
                    cholesterol
                )

                update_patient((
                    full_name,
                    str(dob),
                    email,
                    glucose,
                    haemoglobin,
                    cholesterol,
                    remarks,
                    patient_id
                ))

                st.success("Patient Updated Successfully")

            except EmailNotValidError:
                st.error("Invalid Email Address")
st.markdown("---")
st.caption("Developed by Rachana Pinnity using Streamlit, SQLite, and AI/ML Prediction Logic")