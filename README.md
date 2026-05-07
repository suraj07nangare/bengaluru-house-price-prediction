<img width="1146" height="767" alt="Screenshot 2026-05-07 113650" src="https://github.com/user-attachments/assets/07327596-f409-43d4-a25a-aac9775e0fbe" />
# 🏡 Bangalore House Price Prediction (End-to-End ML System)

## 📌 Project Overview
This is a production-style Machine Learning project that predicts house prices in Bangalore based on features such as location, total square feet, BHK, and bathrooms.

The system is built using a full-stack ML architecture:
- Machine Learning model for prediction
- FastAPI backend for serving predictions
- Streamlit frontend for user interaction

---

## 🎯 Objective
To design and implement an end-to-end machine learning system that:
- Trains regression models on real-world housing data
- Serves predictions via REST API (FastAPI)
- Provides an interactive UI using Streamlit
- Demonstrates production-level ML deployment skills

---

## 📊 Dataset
- Source: Kaggle (Bangalore House Price Dataset)
- Key Features:
  - location
  - total_sqft
  - BHK
  - bathrooms

---

## 🧠 Machine Learning Models Used
- Linear Regression
- Lasso Regression
- Ridge Regression (Final Model Selected)

✔ Ridge Regression was selected after performance comparison based on accuracy and generalization.

---

## ⚙️ Tech Stack
- Python 🐍
- Pandas
- NumPy
- Scikit-learn
- FastAPI ⚡ (Backend API)
- Streamlit 🎨 (Frontend UI)
- Jupyter Notebook

---

## 🏗️ System Architecture

- User Input (Streamlit UI)
- ↓
- FastAPI Backend (REST API)
- ↓
- Preprocessed Features
- ↓
- ML Model (Ridge Regression)
- ↓
- Predicted House Price
- ↓
- Displayed in UI

---

## 🚀 Features
- Clean Streamlit web interface
- Input house details (location, BHK, sqft, bathrooms)
- Real-time house price prediction
- FastAPI backend for model inference
- Model saved using Pickle/Joblib
- Modular and scalable project structure
- Local deployment support

---

## 📈 ML Workflow
1. Data Collection (Kaggle)
2. Data Cleaning & Preprocessing
3. Feature Engineering
4. Model Training (Linear, Lasso, Ridge)
5. Model Evaluation
6. Model Selection (Ridge Regression)
7. Model Serialization (Pickle/Joblib)
8. FastAPI Backend Development
9. Streamlit Frontend Integration

---

## 🖥️ How to Run Locally

### 1️⃣ Clone the repository
- bash
- git clone https://github.com/your-username/bangalore-house-price-prediction.git
- cd bangalore-house-price-prediction
### 2️⃣ Create virtual environment (optional but recommended)
- python -m venv venv
- source venv/bin/activate   # Mac/Linux
- venv\Scripts\activate      # Windows
### 3️⃣ Install dependencies
pip install -r requirements.txt
### 4️⃣ Run FastAPI Backend
- uvicorn app.main:app --reload
- http://127.0.0.1:8000 (run at )
### 5️⃣ Run Streamlit Frontend
streamlit run app/app.py


### 👨‍💻 Author

- Suraj Nangare
- Aspiring AI/ML Engineer 🚀
