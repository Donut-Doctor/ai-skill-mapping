from sklearn.ensemble import RandomForestClassifier
import numpy as np
import joblib

# fake training data
X = np.random.rand(100, 11)
y = np.random.choice(
    ["Data Scientist", "Software Developer", "ML Engineer", "Data Analyst"],
    100
)

model = RandomForestClassifier()
model.fit(X, y)

joblib.dump(model, "model.pkl")
print("model.pkl created")
