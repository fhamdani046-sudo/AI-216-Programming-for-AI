# ?? PropertyAI - Real Estate Price Prediction Tool

A Python-based machine learning project that predicts real estate property prices using **Linear Regression**. This project is structured using Object-Oriented Programming (OOP) principles and integrates fundamental data science libraries (`pandas`, `numpy`, and `scikit-learn`).

---

## ?? Features

* **Object-Oriented Design:** Built using a modular Python class (`PropertyAI`) to manage data handling, training, and prediction flows.
* **Automated Dataset Generation:** Automatically generates a sample housing dataset if the CSV file is missing.
* **Data Preprocessing & Feature Engineering:** Handles missing values, cleans data, and computes derived metrics like **price per square foot**.
* **Machine Learning Pipeline:** Splitting data (`train_test_split`), training a `LinearRegression` model, and evaluating it using **R² Score** and **Mean Absolute Error (MAE)**.
* **Interactive Prediction & Decision Logic:** Prompts user inputs for property details (`area`, `bedrooms`, `age`) and categorizes the predicted property as either **Luxury Property** or **Budget Friendly**.

---

## ??? Tech Stack & Libraries

* **Python 3.x**
* **Pandas** (Data manipulation and CSV handling)
* **NumPy** (Numerical and array operations)
* **Scikit-Learn** (Machine learning model and evaluation metrics)

---

## ?? Installation & Setup

1. **Clone the Repository:**
   ```bash
   git clone [https://github.com/fhamdani046-sudo/AI-216-Programming-for-AI/tree/main]