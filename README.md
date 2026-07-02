# Prediction of Discharge Capacity in Lithium Metal Batteries

Machine Learning-Based Prediction of Battery State of Health (SoH) and Discharge Capacity using Electrochemical Impedance Spectroscopy (EIS)

---

## 📌 Overview

Lithium Metal Batteries (LMBs) are considered one of the most promising next-generation energy storage technologies due to their exceptionally high theoretical energy density. However, accurately estimating battery degradation and predicting future discharge capacity remain challenging because of complex electrochemical aging mechanisms. Recent studies have shown that machine learning models can effectively leverage Electrochemical Impedance Spectroscopy (EIS) data to predict battery State of Health (SoH) and discharge capacity with high accuracy. 

This project investigates the use of machine learning techniques to predict the discharge capacity of lithium metal batteries directly from EIS measurements, eliminating the need for complex equivalent-circuit fitting and expert-driven interpretation.

---

## 🔋 Background

Electrochemical Impedance Spectroscopy (EIS) is a non-destructive diagnostic technique widely used to analyze electrochemical systems and battery degradation behavior.

Traditional EIS analysis generally requires:

- Equivalent circuit modeling
- Parameter fitting
- Expert interpretation

These procedures can be time-consuming and highly dependent on domain expertise. Machine learning provides a faster and more scalable alternative by learning hidden relationships between impedance characteristics and battery health indicators.

---

## 🎯 Objectives

The main objectives of this project are:

- Predict battery discharge capacity using EIS measurements
- Estimate battery State of Health (SoH)
- Identify influential impedance features
- Compare machine learning model performance
- Improve battery diagnostic efficiency through data-driven approaches

---

## 📊 Dataset

The dataset contains Electrochemical Impedance Spectroscopy (EIS) measurements collected from lithium metal batteries during cycling tests.

### Input Features

Typical EIS features include:

- Frequency
- Real Impedance (Z')
- Imaginary Impedance (Z'')
- Phase Shift

### Target Variable

- Discharge Capacity

---

## 🤖 Machine Learning Models

Several machine learning models can be applied to battery health prediction tasks, including:

- Random Forest Regressor
- XGBoost Regressor
- CatBoost Regressor
- Gradient Boosting Regressor

The goal is to compare their predictive capabilities and identify the most effective approach for discharge-capacity estimation.

---

## 📈 Key Findings

According to the referenced study:

- Machine learning models achieved prediction accuracies exceeding 95% for lithium metal battery health estimation.
- Phase Shift was identified as one of the most significant features contributing to model performance. 
- Data-driven approaches can effectively diagnose degradation mechanisms without requiring extensive electrochemical modeling.
- EIS-based machine learning enables rapid and reliable battery state monitoring.

---

## 📂 Repository Structure

```text
Prediction-of-Discharge-Capacity-in-Lithium-Metal-Batteries
│
├── original_data/
├── backup/
├── catboost_info/
├── timestep.ipynb
└── README.md
```

---

## 🛠️ Tech Stack

- Python
- Pandas
- NumPy
- Scikit-Learn
- CatBoost
- XGBoost
- Matplotlib
- Seaborn
- Jupyter Notebook

---

## 🚀 Workflow

```text
EIS Measurements
        │
        ▼
Data Preprocessing
        │
        ▼
Feature Engineering
        │
        ▼
Model Training
(Random Forest / XGBoost / CatBoost)
        │
        ▼
Discharge Capacity Prediction
        │
        ▼
State of Health Estimation
```

---

## 📚 Reference

Jinsoo Yoon, Seoyoung Chae, Chaeyoung Jeong, Minju Lee, Sohui Jang, Kyoohee Woo, Hyungmin Cho, and Wooseok Yang,

**Machine Learning-Assisted Prediction of State of Health in Lithium Metal Batteries with Electrochemical Impedance Spectroscopy**

*Small Science*, 2025. 

DOI:
https://doi.org/10.1002/smsc.202500277

---

## 📧 Contact

If you have any questions or suggestions regarding this project, feel free to create an issue or reach out through GitHub.

⭐ If you found this repository useful, please consider giving it a star.
