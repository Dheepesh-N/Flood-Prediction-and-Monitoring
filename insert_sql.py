import pyodbc
from flask import Flask, request, jsonify
import joblib
import pandas as pd

app = Flask(__name__)

# Load trained ML model
model = joblib.load("flood_model.pkl")

# SQL Server connection
conn_str = (
    "Driver={ODBC Driver 17 for SQL Server};"
    "Server=YOUR_SERVER_NAME;"
    "Database=YOUR_DATABASE_NAME;"
    "Trusted_Connection=yes;"
)
conn = pyodbc.connect(conn_str)
cursor = conn.cursor()

@app.route('/api/sensor', methods=['POST'])
def sensor_input():
    data = request.json

    # Prepare input for ML model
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

    # Insert into SQL Server
    cursor.execute("""
        INSERT INTO FloodReadings (rainfall_mm, water_level_cm, blockage_detected,
                                   turbidity, gas_level, flow_rate, flood_risk, lat, lon)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (data['rainfall_mm'], data['water_level_cm'], data['blockage_detected'],
          data['turbidity'], data['gas_level'], data['flow_rate'], risk,
          data.get('lat', None), data.get('lon', None)))
    conn.commit()

    return jsonify({"FloodRisk": risk})

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000)
