# 🌍 Human Development Index (HDI) Prediction System

## 📌 Artificial Intelligence & Machine Learning Project

The **Human Development Index (HDI) Prediction System** is an Artificial Intelligence and Machine Learning project that predicts a country's human development category using a **Decision Tree Classifier**.

The system analyzes important development indicators related to **health, education, and standard of living** and classifies a country into one of four human development categories:

* 🟢 Very High
* 🔵 High
* 🟡 Medium
* 🔴 Low

The project provides a simple and interactive **Flask web application** where users can enter development indicators and receive an AI-based prediction.

---

## 🎯 Project Objective

The main objective of this project is to demonstrate how Machine Learning can be applied to analyze human development indicators and predict the development category of a country.

The system considers the following indicators:

* **Life Expectancy**
* **Mean Years of Schooling**
* **Expected Years of Schooling**
* **GNI per Capita (PPP)**

By analyzing these indicators, the trained Decision Tree model predicts the corresponding HDI development category.

> **Note:** This project is developed as an educational AI/ML demonstration. The included sample dataset is synthetic and is not an official UNDP HDI dataset.

---

## 🤖 Machine Learning Model

### Decision Tree Classifier

The project uses a **Decision Tree Classifier**, a supervised machine learning algorithm used for classification problems.

The model learns relationships between development indicators and HDI categories from the training dataset.

### Input Features

| Feature                     | Description                                          |
| --------------------------- | ---------------------------------------------------- |
| Life Expectancy             | Average number of years a person is expected to live |
| Mean Years of Schooling     | Average years of education completed                 |
| Expected Years of Schooling | Expected years of education for children             |
| GNI per Capita              | Gross National Income per person based on PPP        |

### Output Classes

The model predicts one of the following categories:

```text
Very High
High
Medium
Low
```

---

## 🌟 Key Features

* ✅ AI-based HDI category prediction
* ✅ Decision Tree Classification
* ✅ Flask web application
* ✅ Simple and user-friendly interface
* ✅ Health, education, and income-based analysis
* ✅ Four HDI classification categories
* ✅ Pre-trained machine learning model
* ✅ Sample dataset included
* ✅ Responsive web interface
* ✅ Complete project documentation

---

## 📊 Project Scenarios

### Scenario 1: Predicting Very High Human Development

A user enters high values for life expectancy, educational attainment, and GNI per capita.

**Example:**

```text
Life Expectancy: 82.5
Mean Years of Schooling: 13.8
Expected Years of Schooling: 18.2
GNI per Capita: 65000
```

The model predicts:

```text
Very High
```

This indicates strong performance across health, education, and standard-of-living indicators.

---

### Scenario 2: Identifying Development Gaps in Emerging Economies

A policymaker enters moderate values for health, education, and income indicators.

**Example:**

```text
Life Expectancy: 71.5
Mean Years of Schooling: 8.2
Expected Years of Schooling: 12.4
GNI per Capita: 9000
```

The model predicts:

```text
Medium
```

This can help identify areas where improvements in healthcare, education, and income generation may contribute to better development outcomes.

---

### Scenario 3: Assessing Countries Requiring Development Intervention

A researcher enters relatively low values for the development indicators.

**Example:**

```text
Life Expectancy: 64.5
Mean Years of Schooling: 5.7
Expected Years of Schooling: 9.8
GNI per Capita: 2800
```

The model predicts:

```text
Low
```

This highlights potential development challenges and can support analysis of areas requiring greater attention.

---

## 🛠️ Technology Stack

### Programming Language

* Python

### Machine Learning

* Scikit-learn
* Decision Tree Classifier
* Pandas

### Web Framework

* Flask

### Frontend

* HTML
* CSS
* JavaScript

### Model Management

* Joblib

---

## 📁 Project Structure

```text
hdi_prediction_ai_project/
│
├── data/
│   └── hdi_sample_data.csv
│
├── model/
│   └── decision_tree_hdi_model.pkl
│
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── script.js
│
├── templates/
│   └── index.html
│
├── app.py
├── train_model.py
├── requirements.txt
├── MODEL_INFO.txt
├── README.md
└── .gitignore
```

---

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/hdi-prediction-ai.git
```

### 2. Navigate to the Project Folder

```bash
cd hdi-prediction-ai
```

### 3. Create a Virtual Environment

For Windows:

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For PowerShell:

```powershell
venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Then activate:

```powershell
venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Train the Machine Learning Model

```bash
python train_model.py
```

The trained model will be saved as:

```text
model/decision_tree_hdi_model.pkl
```

### 7. Run the Flask Application

```bash
python app.py
```

### 8. Open the Application

Open your browser and visit:

```text
http://127.0.0.1:5000
```

---

## 🖥️ How the Application Works

```text
User Input
    │
    ▼
Development Indicators
    │
    ├── Life Expectancy
    ├── Mean Years of Schooling
    ├── Expected Years of Schooling
    └── GNI per Capita
    │
    ▼
Decision Tree Classifier
    │
    ▼
HDI Prediction
    │
    ├── Very High
    ├── High
    ├── Medium
    └── Low
```

---

## 🔮 Future Enhancements

The project can be further improved by adding:

* 📊 Interactive HDI data visualizations
* 🌍 Country-wise HDI comparison
* 📈 Historical HDI trend analysis
* 🤖 Comparison of multiple ML algorithms
* 🌲 Random Forest Classification
* 📉 Logistic Regression
* 🚀 XGBoost Classification
* 📋 Confusion Matrix visualization
* 🔍 Feature importance analysis
* 🧠 Explainable AI using SHAP
* ☁️ Cloud deployment
* 📱 Improved mobile responsiveness
* 🗃️ Integration with official HDI datasets

---

## ⚠️ Disclaimer

This project is intended for **educational and demonstration purposes**.

The sample dataset included in this repository is synthetic and should not be interpreted as official country-level HDI data. For research or policy applications, official datasets and methodologies from authoritative sources should be used.

---

## 👩‍💻 Author

**Manisha Bangi**

Aspiring AI/ML and Data Analytics Enthusiast

### Areas of Interest

* Artificial Intelligence
* Machine Learning
* Data Analytics
* Python
* Flask
* Data Science

---

## ⭐ If You Like This Project

If you find this project useful, consider giving the repository a ⭐ on GitHub!
