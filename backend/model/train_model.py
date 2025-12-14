# backend/model/train_model.py
"""
Train a multiclass career classifier on your CSV and save artifacts:
- backend/model/scaler.joblib
- backend/model/career_rf.joblib
- backend/model/label_encoder.joblib
- backend/model/career_classes.joblib
"""
import os
import joblib
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.metrics import classification_report

# ---------- CONFIG ----------
DATA_PATH = "/mnt/data/skill_assessment_mapping_50000.csv"
OUT_DIR = os.path.join(os.path.dirname(__file__), "")
MODEL_DIR = os.path.join(OUT_DIR, "")
os.makedirs(MODEL_DIR, exist_ok=True)
RANDOM_STATE = 42
TEST_SIZE = 0.2
# ----------------------------

print("Loading dataset:", DATA_PATH)
df = pd.read_csv(DATA_PATH)

# Select features present in dataset (numeric score columns)
default_features = [
    "Programming_Score", "Data_Analysis_Score", "Web_Development_Score",
    "Database_Management_Score", "Cloud_Computing_Score", "Machine_Learning_Score",
    "Cybersecurity_Score", "Written_Communication_Score", "Verbal_Communication_Score",
    "Presentation_Skills_Score", "Problem_Solving_Score",
    "Skill_Match_Percentage", "Career_Fit_Score", "Learning_Agility_Score",
    "Industry_Readiness_Score", "Skill_Gap_Index"
]

feature_cols = [c for c in default_features if c in df.columns]
if not feature_cols:
    raise RuntimeError("No feature columns found in CSV. Check column names.")

print("Using features:", feature_cols)

# Target
TARGET = "Predicted_Job_Role"
if TARGET not in df.columns:
    raise RuntimeError(f"Target column '{TARGET}' not found in CSV.")

# Drop rows missing the target
df = df.dropna(subset=[TARGET])
df = df.reset_index(drop=True)

# Prepare X
X = df[feature_cols].copy()
# Convert numeric-ish columns to numeric and fill missing with median
for c in X.columns:
    X[c] = pd.to_numeric(X[c], errors="coerce")
    med = X[c].median()
    X[c] = X[c].fillna(med)

# Label encode target
y_raw = df[TARGET].astype(str).copy()
le = LabelEncoder()
y = le.fit_transform(y_raw)
career_classes = list(le.classes_)

print("Detected career classes (n={}): {}".format(len(career_classes), career_classes))

# Scale features
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Train/test split (stratify by label)
X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y, test_size=TEST_SIZE, stratify=y, random_state=RANDOM_STATE
)

# Train RandomForest
rf = RandomForestClassifier(n_estimators=300, n_jobs=-1, random_state=RANDOM_STATE)
print("Training RandomForest...")
rf.fit(X_train, y_train)

# Evaluate
print("Evaluating on test set...")
y_pred = rf.predict(X_test)
print(classification_report(y_test, y_pred, target_names=career_classes))

# Save artifacts
print("Saving artifacts to:", MODEL_DIR)
joblib.dump(scaler, os.path.join(MODEL_DIR, "scaler.joblib"))
joblib.dump(rf, os.path.join(MODEL_DIR, "career_rf.joblib"))
joblib.dump(le, os.path.join(MODEL_DIR, "label_encoder.joblib"))
joblib.dump(career_classes, os.path.join(MODEL_DIR, "career_classes.joblib"))

# Also save JSON meta for frontend/other services
meta = {
    "feature_cols": feature_cols,
    "num_classes": len(career_classes),
    "career_classes": career_classes
}
import json
with open(os.path.join(MODEL_DIR, "model_meta.json"), "w", encoding="utf-8") as f:
    json.dump(meta, f, indent=2)

print("Training complete. Artifacts saved.")
