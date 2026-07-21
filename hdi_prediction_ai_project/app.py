from flask import Flask, render_template, request
import joblib
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "model" / "decision_tree_hdi_model.pkl"

app = Flask(__name__)
model = joblib.load(MODEL_PATH)

DESCRIPTIONS = {
    "Very High": "The indicators suggest strong performance in health, education, and standard of living.",
    "High": "The country demonstrates good human development, with some opportunities for further improvement.",
    "Medium": "The country has moderate human development. Improvements in healthcare, education, and income could raise outcomes.",
    "Low": "The indicators point to significant development challenges that may require targeted policy intervention."
}

@app.route("/", methods=["GET", "POST"])
def index():
    prediction = None
    description = None
    values = {}

    if request.method == "POST":
        try:
            values = {
                "life_expectancy": float(request.form["life_expectancy"]),
                "mean_years_schooling": float(request.form["mean_years_schooling"]),
                "expected_years_schooling": float(request.form["expected_years_schooling"]),
                "gni_per_capita": float(request.form["gni_per_capita"])
            }

            features = pd.DataFrame([values])
            prediction = model.predict(features)[0]
            description = DESCRIPTIONS.get(prediction, "Prediction completed successfully.")
        except (ValueError, KeyError):
            prediction = "Invalid Input"
            description = "Please enter valid numeric values for all fields."

    return render_template(
        "index.html",
        prediction=prediction,
        description=description,
        values=values
    )

if __name__ == "__main__":
    app.run(debug=True)
