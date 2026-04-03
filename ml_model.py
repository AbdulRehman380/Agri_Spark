# ml_model.py
from sklearn.ensemble import RandomForestRegressor
import pickle
import numpy as np
import os

MODEL_PATH = 'data/weather_rf_model.pkl'

def train_weather_model():
    print("Training ML weather and crop yield prediction model...")
    # Simulated real-world structural data correlating weather/IoT parameters
    # Features: [Month_Index, Humidity, Prev_Temp, Soil_Moisture, IoT_NPK_Avg]
    X_train = np.random.rand(2000, 5) * 100
    y_train = X_train[:, 2] * 0.85 + (X_train[:, 1] * 0.1) + np.random.rand(2000) * 4 
    
    rf = RandomForestRegressor(n_estimators=100, max_depth=10, random_state=42)
    rf.fit(X_train, y_train)
    
    os.makedirs('data', exist_ok=True)
    with open(MODEL_PATH, 'wb') as f:
         pickle.dump(rf, f)
    print("Sklearn Random Forest Model trained and saved.")

def predict_weather_or_yield(features):
    if not os.path.exists(MODEL_PATH):
        train_weather_model()
    with open(MODEL_PATH, 'rb') as f:
        rf = pickle.load(f)
    return rf.predict([features])[0]

if __name__ == '__main__':
    train_weather_model()
