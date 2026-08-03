# 📡 Telecom Customer Churn Prediction

A Machine Learning web application that predicts whether a telecom customer is likely to **churn (leave the service)** using a trained **Random Forest Classifier**.

The application provides an interactive interface where users can enter customer information and receive real-time churn predictions through a deployed Streamlit application.

---

## 🚀 Live Demo

You can try the deployed application here:

🔗 https://telecomcustomerchurnprediction-2r5zjrwgxpg6ddknc54j3h.streamlit.app/

---

# 📌 Project Overview

Customer churn prediction is an important task for telecom companies because retaining existing customers is more cost-effective than acquiring new ones.

This project uses Machine Learning techniques to analyze customer behavior and predict whether a customer is likely to discontinue telecom services.

The complete workflow includes:

- Data preprocessing
- Exploratory Data Analysis
- Feature engineering
- Model training
- Model evaluation
- Model deployment using Streamlit

---

# 🤖 Machine Learning Model

## Algorithm Used

### Random Forest Classifier

Random Forest is an ensemble learning algorithm that combines multiple decision trees to improve prediction accuracy, reduce overfitting, and provide reliable classification results.

---

# 🔄 Machine Learning Workflow

```
Dataset
   |
   ↓
Data Cleaning
   |
   ↓
Exploratory Data Analysis
   |
   ↓
Feature Engineering
   |
   ↓
Encoding & Preprocessing
   |
   ↓
Random Forest Model Training
   |
   ↓
Model Evaluation
   |
   ↓
Save Model (.pkl)
   |
   ↓
Streamlit Deployment
```

---

# 📊 Model Performance

The trained Random Forest Classifier achieved excellent performance on the test dataset.

## Evaluation Metrics

| Metric | Score |
|---|---|
| Accuracy | 96.67% |
| Precision | 97% |
| Recall | 93% |
| F1 Score | 95% |

---

## Classification Report

```
              precision    recall    f1-score    support

Class 0          0.96       0.99       0.97        156

Class 1          0.97       0.93       0.95         84


Accuracy                              0.97        240

Macro Avg        0.97       0.96       0.96        240

Weighted Avg     0.97       0.97       0.97        240
```

---

## Confusion Matrix

```
[[154   2]
 [  6  78]]
```

### Interpretation:

- Correctly classified non-churn customers: **154**
- Incorrectly classified non-churn customers: **2**
- Correctly classified churn customers: **78**
- Missed churn customers: **6**

---

# 📂 Project Structure

```
Telecom_Customer_Churn_Prediction/

│
├── app.py
├── requirements.txt
├── runtime.txt
│
├── churn_model.pkl
├── scaler.pkl
├── columns.pkl
│
└── README.md
```

---

# 🛠️ Technologies Used

## Programming Language

- Python

## Machine Learning

- Scikit-learn
- Random Forest Classifier
- Joblib

## Data Processing

- Pandas
- NumPy

## Visualization

- Matplotlib
- Seaborn

## Deployment

- Streamlit
- GitHub
- Streamlit Community Cloud

---

# 📥 Input Features

The model uses customer-related information including:

- Age
- Gender
- City
- Education Level
- Employment Status
- Monthly Income
- Monthly Bill
- Internet Usage
- Call Minutes
- Tenure Days
- Signup Month
- Other customer attributes

---

# 🖥️ Application Features

✅ Interactive customer information form  
✅ Real-time churn prediction  
✅ Machine Learning powered classification  
✅ Modern Streamlit interface  
✅ Fast prediction response  
✅ Cloud deployment ready  

---

# 🧠 Model Files

### `churn_model.pkl`

Contains the trained Random Forest Classifier used for prediction.

### `scaler.pkl`

Contains preprocessing transformation used before prediction.

### `columns.pkl`

Stores the final feature order used during model training to ensure prediction consistency.

---

# 📦 Installation & Setup

Clone the repository:

```bash
git clone https://github.com/yourusername/Telecom_Customer_Churn_Prediction.git
```

Navigate into the project directory:

```bash
cd Telecom_Customer_Churn_Prediction
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

---

# 🌐 Deployment

The application is deployed using:

**Streamlit Community Cloud**

Live Application:

https://telecomcustomerchurnprediction-2r5zjrwgxpg6ddknc54j3h.streamlit.app/

---

# 🚀 Future Improvements

- Add churn probability percentage
- Add customer risk level prediction
- Add SHAP explainability
- Add retention recommendations
- Deploy using FastAPI backend

---

# 👨‍💻 Author

**Abrar Hussain**

Machine Learning Developer

---

# 📜 License

This project is created for educational and portfolio purposes.
