import joblib
import pandas as pd
# Load trained model
model = joblib.load("flood_model.pkl")

# Example new sensor reading
# Create test cases with realistic sensor readings
test_inputs = pd.DataFrame([
    [130, 40, 1, 680, 490, 7],   # Heavy rain + blockage
    [80, 20, 0, 300, 200, 15],   # Moderate rain + clear drain
    [200, 70, 1, 800, 600, 3]    # Extreme rain + blockage
], columns=['rainfall_mm','water_level_cm','blockage_detected','turbidity','gas_level','flow_rate'])

# Predict flood risk
predictions = model.predict(test_inputs)

# Print results
for i, pred in enumerate(predictions):
    print(f"Test Case {i+1}: Flood Risk = {'High' if pred == 1 else 'Low'}")