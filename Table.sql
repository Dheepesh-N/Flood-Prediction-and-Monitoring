CREATE TABLE FloodReadings (
    id INT IDENTITY PRIMARY KEY,
    timestamp DATETIME DEFAULT GETDATE(),
    rainfall_mm INT,
    water_level_cm INT,
    blockage_detected BIT,
    turbidity INT,
    gas_level INT,
    flow_rate INT,
    flood_risk VARCHAR(10),
    lat FLOAT,
    lon FLOAT
);
