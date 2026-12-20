import joblib
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

np.random.seed(42)
n_samples = 5000

wl_number = np.random.randint(1, 150, n_samples)
days_left = np.random.randint(1, 60, n_samples)
travel_class = np.random.choice([0, 1, 2], n_samples)
is_festival = np.random.choice([0, 1], n_samples, p=[0.8, 0.2])

score = (
    (days_left * 1.2) - (wl_number * 0.9) - (is_festival * 25) + (travel_class * 8)
)
prob = 1 / (1 + np.exp(-score / 15))
confirmed = (np.random.rand(n_samples) < prob).astype(int)

df = pd.DataFrame({
    "wl_number": wl_number,
    "days_left": days_left,
    "travel_class": travel_class,
    "is_festival": is_festival,
    "confirmed": confirmed,
})

df.to_csv("data/train_wl_data.csv", index=False)

X = df[["wl_number", "days_left", "travel_class", "is_festival"]]
y = df["confirmed"]

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X, y)

joblib.dump(model, "ml/confirm_model.pkl")
print("✅ Model ban gaya aur ml/confirm_model.pkl mein save ho gaya!")