# Employee Turnover Intention Prediction

A machine learning web application built with **Streamlit** and **Scikit-learn** to predict whether a healthcare employee has a **Turnover Intention** (`Yes` or `No`) based on workplace, mental health, and job satisfaction factors.

---

## Project Overview

Employee turnover in healthcare impacts both operational efficiency and patient care. This project analyzes a dataset of 5,000 healthcare employee records to identify key drivers of attrition—such as stress levels, burnout frequency, job satisfaction, and workplace environment—and deploys a trained **Decision Tree Classifier** through an interactive Streamlit interface.

---

## Dataset Summary

- **File:** `mental_health.csv`
- **Records:** 5,000 rows, 10 columns (no missing values, no duplicate entries)
- **Target Variable:** `Turnover Intention` (`Yes` / `No`)

### Input Features Used for Prediction
| Feature | Type | Description / Values |
| :--- | :--- | :--- |
| **Stress Level** | Numerical | Scale from `0` to `10` |
| **Job Satisfaction** | Numerical | Scale from `1` to `5` |
| **Mental Health Absences** | Numerical | Number of absences (`0` to `15`) |
| **Department** | Categorical | Pediatrics, Laboratory, Assisted Living, Outpatient Services, General Medicine, Radiology, Administration, ICU, Specialty Care, General Practice |
| **Workplace Factor** | Categorical | Heavy Workload, Safety Concerns, Poor Work Environment, Work-Life Imbalance, Career Stagnation, Emotional Demands, Unclear Job Expectations, Job Insecurity |
| **Burnout Frequency** | Categorical | Often, Occasionally, Never |
| **Access to EAPs** | Categorical | Employee Assistance Programs (`Yes` / `No`) |

*(Note: `Employee ID` was dropped as a unique identifier, and `Employee Type` was dropped during feature selection due to redundancy with `Department`.)*

---

## Tech Stack

- **Language:** Python
- **Data Processing & EDA:** Pandas, NumPy, Matplotlib, Seaborn
- **Machine Learning:** Scikit-learn (`1.7.2`) — `DecisionTreeClassifier` (Entropy criterion)
- **Web Framework:** Streamlit
- **Model Serialization:** Pickle

---

## Project Structure

```text
Employee_Turnover_Prediction/
├── app.py                      # Streamlit web application
├── turnover_intent_model.pkl   # Trained Decision Tree model
├── requirements.txt            # Project dependencies
├── README.md                   # Project documentation
└── notebook.ipynb              # EDA, preprocessing, and model training notebook
