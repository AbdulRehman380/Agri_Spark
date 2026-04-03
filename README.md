# AgriSpark v2 🌱

AgriSpark is an advanced, AI-powered progressive web application designed to empower farmers with localized agricultural data, machine learning crop predictions, predictive weather forecasts, and deep-learning visual disease diagnostics—all delivered in seamless multi-lingual voice interactions.

## 🚀 Features

- **Progressive Web App (PWA)**: Fully installable on mobile devices with offline caching via Service Workers.
- **Multimodal AI Vision & Custom ML**: 
  - Integrated with **Google Gemini 1.5 Pro** for extremely accurate crop image/video deep learning.
  - Custom `scikit-learn` Random Forest algorithms for automated yield and thermal predictions (`ml_model.py`).
- **Dynamic Real-time Weather**: Intelligent contextual querying via the live **Open-Meteo API**.
- **IoT Sensor Platform**: Built-in SQLite structures scaling seamlessly to NPK and Soil Moisture hardware metrics (`/iot/update`).
- **Multi-lingual Voice UI**: Speaks responsive intent-driven advice (in dialects like Urdu, Hindi, Marathi, etc.) with deterministic logic and toggleable UI buttons.

## ⚙️ Installation & Usage

1. **Clone the Repository:**
    ```bash
    git clone https://github.com/AbdulRehman380/Agri_Spark.git
    cd Agri_Spark
    ```

2. **Setup the Virtual Environment:**
    ```bash
    python -m venv venv
    .\venv\Scripts\Activate.ps1   # On Windows
    pip install -r requirements.txt
    ```

3. **Train the ML Predictive Model (First run only):**
    ```bash
    python ml_model.py
    ```

4. **Start the Central Application:**
    ```bash
    python app.py
    ```

5. **Access the Interface:**
    Navigate to `http://localhost:5000` via your web browser. 

*Optional: Set your `GEMINI_API_KEY` system environment variable for true Multimodal AI Vision. Without it, the system will execute using its powerful offline image-hashing prototype algorithm.*
