# 🩺 Health Prediction Application

## 📌 Overview

This project is a Health Prediction Application developed using Python and Streamlit.

The application performs CRUD operations on patient records and predicts possible health risks using blood test values such as Glucose, Haemoglobin, and Cholesterol.

The system also integrates with an external API to demonstrate API communication and backend integration.

## 🚀 Features

- Add Patient Records
- View Patient Records
- Update Patient Details
- Delete Patient Records
- Health Risk Prediction
- Input Validation
- SQLite Database Storage
- Search Functionality
- External API Integration
- Dashboard Metrics

## 🧠 Prediction Logic

| Condition | Logic |
|---|---|
| Diabetes Risk | Glucose > 140 |
| Possible Anemia | Haemoglobin < 12 |
| Heart Disease Risk | Cholesterol > 240 |
| Healthy | Normal Values |

## 🛠 Technologies Used

- Python
- Streamlit
- SQLite
- Pandas
- Requests
- Scikit-learn

## 📂 Project Structure

```text
HealthPredictionApp/
│
├── app.py
├── database.py
├── predictor.py
├── requirements.txt
├── README.md
└── patients.db
```

## ▶ Run the Application

```bash
streamlit run app.py
```

## 📸 Screenshots
![img png](img.png)

## 👩‍💻 Developer

Rachana Pinnity