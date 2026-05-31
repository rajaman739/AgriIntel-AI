# 🌾 AgriIntel AI - Smart Crop Recommendation System

## Overview

Agriculture plays a vital role in feeding the world's growing population. However, selecting the right crop for a particular soil and environmental condition remains a challenge for many farmers.
AgriIntel AI is a Machine Learning-powered Crop Recommendation System that helps users identify the most suitable crop based on key agricultural parameters such as soil nutrients, temperature, humidity, pH, and rainfall.
The system uses a Random Forest Classifier trained on agricultural data and provides intelligent crop recommendations through an interactive Streamlit dashboard.

---

## Problem Statement

Farmers often rely on traditional methods, experience, or trial-and-error approaches to decide which crop to cultivate. Incorrect crop selection can lead to:

- Reduced yield
- Poor soil utilization
- Financial losses
- Increased resource consumption

This project aims to assist in data-driven decision-making by recommending crops based on scientific and environmental factors.

---

## Objectives

The main objectives of this project are:

- Analyze agricultural data using Exploratory Data Analysis (EDA)
- Train a machine learning model capable of predicting suitable crops
- Build an interactive web application for real-time predictions
- Provide accurate and easy-to-understand crop recommendations

---

## Dataset Features

The model takes the following input parameters:

### Input Parameters

The recommendation model uses seven important agricultural factors as input:

* **Nitrogen (N):** Measures the amount of nitrogen available in the soil, which is essential for healthy plant growth and leaf development.
* **Phosphorus (P):** Indicates the phosphorus content of the soil, helping in root development and energy transfer within plants.
* **Potassium (K):** Represents the potassium level in the soil, which improves crop quality and resistance to diseases.
* **Temperature:** The average environmental temperature (in °C) where the crop will be cultivated.
* **Humidity:** The amount of moisture present in the air, expressed as a percentage.
* **Soil pH:** Indicates the acidity or alkalinity of the soil, which affects nutrient availability to plants.
* **Rainfall:** The expected rainfall (in mm) in the cultivation area.

Based on these parameters, the machine learning model predicts the most suitable crop for cultivation.

Target Variable:

- Recommended Crop

Examples of crops included in the dataset:

- Rice
- Maize
- Chickpea
- Kidney Beans
- Cotton
- Coffee
- Mango
- Watermelon
- Coconut
- Pomegranate
- And many more

---

## Project Workflow

### 1. Data Collection

The crop recommendation dataset was collected and stored in CSV format.

### 2. Data Exploration

Exploratory Data Analysis (EDA) was performed to:

- Understand data distribution
- Detect missing values
- Study feature relationships
- Visualize crop distribution

### 3. Data Preprocessing

- Feature-target separation
- Label Encoding of crop names
- Train-Test Split

### 4. Model Training

A Random Forest Classifier was trained using Scikit-Learn.

Reasons for selecting Random Forest:

- High accuracy
- Handles non-linear relationships
- Less prone to overfitting
- Robust performance on tabular datasets

### 5. Model Evaluation

The trained model achieved approximately:

**Accuracy: 99.3%**

Evaluation metrics included:

- Accuracy Score
- Classification Report

### 6. Deployment

A Streamlit-based dashboard was developed to allow users to enter agricultural parameters and receive crop recommendations instantly.

---

## Technology Stack

### Programming Language

- Python

### Libraries Used

- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-Learn
- Joblib
- Streamlit

### Tools

- Jupyter Notebook
- Visual Studio Code
- Git
- GitHub

---

## Project Structure

```text
AgriIntel-AI
│
├── api
├── dashboard
│   └── app.py
│
├── data
│   └── crop_recommendation.csv
│
├── docs
│
├── models
│   ├── crop_recommendation_model.pkl
│   └── label_encoder.pkl
│
├── notebooks
│   └── EDA.ipynb
│
├── src
│   └── predict.py
│
├── tests
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## How to Run the Project

### Clone Repository

```bash
git clone <repository-link>
cd AgriIntel-AI
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Streamlit Application

```bash
cd dashboard
streamlit run app.py
```

---

## Sample Prediction

Input:

- Nitrogen = 90
- Phosphorus = 42
- Potassium = 43
- Temperature = 20.8°C
- Humidity = 82%
- pH = 6.5
- Rainfall = 202 mm

Output:

🌾 Recommended Crop: Rice

---

## Future Enhancements

This project can be expanded further by adding:

- Weather API Integration
- Fertilizer Recommendation System
- Crop Yield Prediction
- Plant Disease Detection
- AI Chatbot for Farmers
- Cloud Deployment (AWS/Azure/GCP)
- Mobile Application

---

## Learning Outcomes

Through this project, I gained practical experience in:

- Data Analysis
- Machine Learning
- Feature Engineering
- Model Evaluation
- Streamlit Development
- Git & GitHub
- End-to-End ML Project Development

---
## Screenshots

### Home Page

![Home Page](docs/home_page.png)

### Prediction Results

![Prediction Results](docs/prediction_result.png)

## Author

Aman Raj
Computer Science Engineering (Blockchain Technology)  
SRM Institute of Science and Technology

