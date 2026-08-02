import streamlit as st
import pandas as pd
import numpy as np
import joblib


# -----------------------------
# Load saved files
# -----------------------------
model = joblib.load("Random_Forest_Classifier.pkl")
scaler = joblib.load("scaler.pkl")
columns = joblib.load("columns.pkl")


# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Telecom Churn Prediction",
    page_icon="📡",
    layout="wide"
)


# -----------------------------
# Custom CSS UI
# -----------------------------
st.markdown("""
<style>

.main {
    background-color: #f7f9fc;
}

h1 {
    color: #1f4e79;
    text-align:center;
}

.card {
    padding:20px;
    border-radius:15px;
    background:white;
    box-shadow:0px 4px 15px rgba(0,0,0,0.1);
}

.stButton>button {
    width:100%;
    height:50px;
    border-radius:12px;
    background:#1f77b4;
    color:white;
    font-size:18px;
}

</style>
""", unsafe_allow_html=True)



# -----------------------------
# Title
# -----------------------------
st.title("📡 Telecom Customer Churn Prediction")

st.write(
"""
This application predicts whether a telecom customer is likely to churn
using a trained Random Forest Classifier.
"""
)


# -----------------------------
# Input Form
# -----------------------------

with st.container():

    st.subheader("Customer Information")

    col1,col2,col3 = st.columns(3)


    with col1:

        age = st.number_input(
            "Age",
            min_value=18,
            max_value=100,
            value=30
        )


        gender = st.selectbox(
            "Gender",
            ["Male","Female"]
        )


        monthly_income = st.number_input(
            "Monthly Income",
            value=50000
        )


        monthly_bill = st.number_input(
            "Monthly Bill",
            value=5000
        )


    with col2:

        internet_usage = st.number_input(
            "Internet Usage (GB)",
            value=20.0
        )


        call_minutes = st.number_input(
            "Call Minutes",
            value=300
        )


        tenure_days = st.number_input(
            "Tenure Days",
            value=500
        )


        signup_month = st.slider(
            "Signup Month",
            1,
            12,
            6
        )


    with col3:

        city = st.selectbox(
            "City",
            [
                "Faisalabad",
                "Gujranwala",
                "Hyderabad",
                "Islamabad",
                "Karachi",
                "Lahore",
                "Multan",
                "Peshawar",
                "Quetta",
                "Rawalpindi",
                "Sialkot"
            ]
        )


        education = st.selectbox(
            "Education Level",
            [
                "Bachelor",
                "Master",
                "PhD",
                "Primary",
                "Secondary"
            ]
        )


        employment = st.selectbox(
            "Employment Status",
            [
                "Employed",
                "Retired",
                "Self-Employed",
                "Student",
                "Unemployed"
            ]
        )


# -----------------------------
# More Inputs
# -----------------------------

st.subheader("Contract & Feedback")


col1,col2,col3 = st.columns(3)


with col1:

    contract = st.selectbox(
        "Contract Type",
        [
            "12-Month",
            "6-Month",
            "Monthly"
        ]
    )


with col2:

    tickets = st.selectbox(
        "Support Tickets",
        [0,1,2,3,4,5,6]
    )


with col3:

    feedback_options = {

        "Billing issues occurred multiple times":0,
        "Coverage is poor in my location":0,
        "Customer support was helpful":0,
        "Frequent call drops in my area":0,
        "Happy with data packages":0,
        "Internet speed is very slow":0,
        "Network quality is good overall":0,
        "Satisfied with the service":0,
        "Service is unreliable during peak hours":0,
        "Too expensive compared to competitors":0

    }


feedback = st.multiselect(
    "Customer Feedback",
    list(feedback_options.keys())
)



# -----------------------------
# Prediction
# -----------------------------

if st.button("🔍 Predict Churn"):


    # create empty dataframe
    input_df = pd.DataFrame(
        0,
        index=[0],
        columns=columns
    )


    # Numerical values
    input_df["age"] = age
    input_df["monthly_income"] = monthly_income
    input_df["monthly_bill"] = monthly_bill
    input_df["internet_usage_gb"] = internet_usage
    input_df["call_minutes"] = call_minutes
    input_df["tenure_days"] = tenure_days
    input_df["signup_month"] = signup_month



    # Gender encoding
    if gender=="Male":
        input_df["gender"]=1
    else:
        input_df["gender"]=0



    # One hot encoding manually

    city_col = "city_" + city
    if city_col in input_df.columns:
        input_df[city_col]=1


    edu_col = "education_level_" + education
    if edu_col in input_df.columns:
        input_df[edu_col]=1


    emp_col = "employment_status_" + employment
    if emp_col in input_df.columns:
        input_df[emp_col]=1


    contract_col = "contract_type_" + contract
    if contract_col in input_df.columns:
        input_df[contract_col]=1


    ticket_col = "support_tickets_" + str(tickets)

    if ticket_col in input_df.columns:
        input_df[ticket_col]=1



    for item in feedback:

        feedback_col = "customer_feedback_" + item

        if feedback_col in input_df.columns:
            input_df[feedback_col]=1



    # Scaling
    scale_columns = [
        'tenure_days',
        'age',
        'monthly_income',
        'call_minutes',
        'monthly_bill',
        'internet_usage_gb',
        'signup_month'
    ]


    input_df[scale_columns] = scaler.transform(
        input_df[scale_columns]
    )


    # Prediction

    prediction = model.predict(input_df)[0]


    probability = model.predict_proba(input_df)[0][1]



    st.divider()


    if prediction == 1:

        st.error(
            f"""
            ⚠️ Customer is likely to CHURN

            Probability: {probability:.2%}
            """
        )

    else:

        st.success(
            f"""
            ✅ Customer is unlikely to churn

            Probability: {probability:.2%}
            """
        )



# -----------------------------
# Footer
# -----------------------------
st.markdown(
"""
---
Made with ❤️ using Streamlit + Random Forest
"""
)