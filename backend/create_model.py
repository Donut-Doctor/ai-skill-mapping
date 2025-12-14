from sklearn.ensemble import RandomForestClassifier
import numpy as np
import joblib

# dummy training data (11 features)
X = np.random.rand(200, 11)
y = np.random.choice(
    ["Data Scientist", "Software Developer", "ML Engineer", "Data Analyst"],
    200
)

model = RandomForestClassifier()
model.fit(X, y)

joblib.dump(model, "model.pkl")
print("model.pkl created successfully")
