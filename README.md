# Student Performance Prediction

Predicting a student's final grade with machine learning based on academic history, attendance, and a few core demographic and study-related features.

## Project Overview

This repository contains a student performance prediction workflow built around the Portuguese/Math student performance dataset. The core goal is to estimate the final grade, `G3`, from earlier performance and contextual features such as study time, failures, absences, `G1`, and `G2`.

The project currently includes:

- A prepared dataset in `dataset/`
- An exploratory analysis notebook in `notebooks/`
- Serialized model artifacts in `models/`
- A lightweight `main.py` script that loads the trained model and dataset

## What The Model Predicts

The target variable is the final grade:

- `G3` - final period grade

Common input features used in the project include:

- `sex`
- `age`
- `studytime`
- `failures`
- `absences`
- `G1`
- `G2`

## Workflow

The typical workflow in this repository is:

1. Load and inspect the student performance dataset.
2. Clean and preprocess the data.
3. Explore relationships between features and the target.
4. Train regression models.
5. Compare metrics such as MAE, MSE, RMSE, and R².
6. Save the best performing model to `models/`.
7. Run `main.py` to confirm the saved model can be loaded successfully.

## Models In The Repository

The notebook work includes regression approaches such as:

- Linear Regression
- Decision Tree Regressor
- Random Forest Regressor

Saved artifacts currently present in the project include:

- `models/student_performance_model.pkl`
- `models/best_student_model.pkl`

## Repository Structure

```text
StudentPerformancePrediction/
├── dataset/
│   ├── SPP.csv
│   ├── SPP_clean.csv
│   ├── StudentPerformance.csv
│   └── archive/
│       ├── Maths.csv
│       └── Portuguese.csv
├── images/
├── models/
├── notebooks/
│   └── EDA.ipynb
├── src/
├── main.py
├── README.md
└── requirements.txt
```

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- Joblib

## Setup

Create and activate a virtual environment, then install the dependencies:

```bash
pip install -r requirements.txt
```

If you are using the provided local virtual environment on Windows, activate it first and then install packages if needed.

## How To Run

Run the validation script from the project root:

```bash
python main.py
```

Expected output includes the dataset shape and a message confirming that the model loaded successfully.

## Notes

- The project is currently centered on offline model training and artifact loading rather than a web app or API.
- The notebook in `notebooks/EDA.ipynb` is the best place to inspect the feature engineering, analysis, and model comparison work.
- If you retrain the model, keep the updated `.pkl` file in `models/` so `main.py` continues to work.