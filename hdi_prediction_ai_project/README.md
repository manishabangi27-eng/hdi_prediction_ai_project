# Human Development Index (HDI) Prediction System

## Artificial Intelligence / Machine Learning Project

This project uses a **Decision Tree Classifier** to predict a country's Human Development category based on four development indicators:

- Life Expectancy
- Mean Years of Schooling
- Expected Years of Schooling
- GNI per Capita (PPP)

The model classifies countries into:

1. Very High
2. High
3. Medium
4. Low

## Project Objective

The objective is to demonstrate how Artificial Intelligence and Machine Learning can be used to analyze human development indicators and classify countries into HDI development tiers.

The project is intended as an educational AI/ML demonstration. The included dataset is a small synthetic sample dataset for demonstration and is **not an official UNDP HDI dataset**.

## Scenarios

### Scenario 1: Predicting Very High Human Development

A user enters high values for life expectancy, educational attainment, and GNI per capita. The Decision Tree model predicts **Very High** human development.

### Scenario 2: Identifying Development Gaps

A policymaker enters moderate values for health, education, and income indicators. The model may predict **Medium** development, helping identify areas where improvements could be considered.

### Scenario 3: Assessing Development Intervention Needs

A researcher enters relatively low indicator values. The model may predict **Low** development, highlighting the need to examine healthcare, education, and income-generation policies.

## Technology Stack

- Python
- Flask
- Pandas
- Scikit-learn
- Joblib
- HTML
- CSS
- JavaScript
- Decision Tree Classifier

## Project Structure

```text
hdi_prediction_ai_project/
│
├── app.py
├── train_model.py
├── requirements.txt
├── README.md
│
├── data/
│   └── hdi_sample_data.csv
│
├── model/
│   └── decision_tree_hdi_model.pkl
│
├── templates/
│   └── index.html
│
└── static/
    ├── css/
    │   └── style.css
    └── js/
        └── script.js
```

## Installation

Open the project folder in VS Code terminal.

### 1. Create a virtual environment

Windows:

```bash
python -m venv venv
```

### 2. Activate the virtual environment

PowerShell:

```powershell
venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, you can run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Train the model

```bash
python train_model.py
```

This creates:

```text
model/decision_tree_hdi_model.pkl
```

### 5. Run the Flask application

```bash
python app.py
```

### 6. Open the application

Visit:

```text
http://127.0.0.1:5000
```

## Example Inputs

### Very High

- Life Expectancy: 82.5
- Mean Years of Schooling: 13.8
- Expected Years of Schooling: 18.2
- GNI per Capita: 65000

### High

- Life Expectancy: 77.5
- Mean Years of Schooling: 10.8
- Expected Years of Schooling: 15.2
- GNI per Capita: 28000

### Medium

- Life Expectancy: 71.5
- Mean Years of Schooling: 8.2
- Expected Years of Schooling: 12.4
- GNI per Capita: 9000

### Low

- Life Expectancy: 64.5
- Mean Years of Schooling: 5.7
- Expected Years of Schooling: 9.8
- GNI per Capita: 2800

## Important Note

HDI classification in this project is a supervised machine-learning demonstration. For a real-world research project, use an authoritative HDI dataset and the official HDI methodology. The four input indicators used here are selected to match the scenario requested for this project.

## Future Enhancements

- Use official historical HDI data.
- Add country selection and country-wise comparisons.
- Add data visualization dashboards.
- Add model accuracy and confusion matrix visualization.
- Compare Decision Tree with Random Forest, Logistic Regression, and XGBoost.
- Add model explainability using feature importance or SHAP.
- Deploy the Flask application using a cloud platform.
