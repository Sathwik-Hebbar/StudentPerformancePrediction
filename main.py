import pandas as pd
import joblib

FEATURE_COLUMNS = [
	"sex",
	"age",
	"studytime",
	"failures",
	"absences",
	"G1",
	"G2",
]

SEX_ENCODING = {"F": 0, "M": 1}


def prepare_sample_input(row: pd.Series) -> pd.DataFrame:
	sample = row[FEATURE_COLUMNS].copy()
	sample["sex"] = SEX_ENCODING.get(sample["sex"], sample["sex"])
	return pd.DataFrame([sample], columns=FEATURE_COLUMNS)


# Load trained model
model = joblib.load("models/best_student_model.pkl")

# Load dataset
df = pd.read_csv("dataset/SPP.csv")

print("Student Performance Prediction Project")
print("Dataset Shape:", df.shape)
print("Model loaded successfully.")

sample_row = df.iloc[0]
sample_input = prepare_sample_input(sample_row)
predicted_grade = model.predict(sample_input)[0]

print("\nSample Prediction")
print("Input features:")
print(sample_input.to_string(index=False))
print(f"Predicted G3: {predicted_grade:.2f}")
print(f"Actual G3: {sample_row['G3']}")