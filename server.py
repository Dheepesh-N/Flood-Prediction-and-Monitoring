from flask import Flask, request, jsonify
import joblib
import pandas as pd

app = Flask(__name__)

# Load trained model
model = joblib.load("flood_model.pkl")

@app.route('/api/sensor', methods=['POST'])
def sensor_input():
    data = request.json
    X_new = pd.DataFrame([[data['rainfall_mm'],
                           data['water_level_cm'],
                           data['blockage_detected'],
                           data['turbidity'],
                           data['gas_level'],
                           data['flow_rate']]],
                         columns=['rainfall_mm','water_level_cm','blockage_detected',
                                  'turbidity','gas_level','flow_rate'])
    prediction = model.predict(X_new)[0]
    risk = "High" if prediction == 1 else "Low"
    return jsonify({"FloodRisk": risk})

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000)
