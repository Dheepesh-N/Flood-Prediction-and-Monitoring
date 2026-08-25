import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import joblib

# Load dataset
data = pd.read_csv("flood_data.csv")

# Features (X) and target (y)
X = data[['rainfall_mm','water_level_cm','blockage_detected',
          'turbidity','gas_level','flow_rate']]
y = data['flood_occurred']


# Split dataset
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train Random Forest model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Evaluate
print("Accuracy:", model.score(X_test, y_test))

# Save model as .pkl
joblib.dump(model, "flood_model.pkl")
print("Model saved as flood_model.pkl")
