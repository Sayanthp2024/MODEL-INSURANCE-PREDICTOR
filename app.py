from flask import Flask, request, jsonify, send_from_directory
import os
import joblib
import pandas as pd
from flask_cors import CORS
from flask_compress import Compress
from functools import lru_cache
import hashlib, json

app = Flask(__name__)
CORS(app)
Compress(app)  # Gzip compress all responses

# Load model once at startup
model_path = os.path.join(os.path.dirname(__file__), "model.pkl")
try:
    model = joblib.load(model_path)
    print("Model loaded successfully.")
except Exception as e:
    print(f"Error loading model: {e}")
    model = None

# Cache up to 512 unique prediction inputs
@lru_cache(maxsize=512)
def cached_predict(data_hash: str, data_json: str):
    df = pd.DataFrame([json.loads(data_json)])
    return float(model.predict(df)[0])

@app.route('/')
def index():
    return send_from_directory(os.path.dirname(__file__), 'index.html')

@app.route('/<path:filename>')
def static_files(filename):
    resp = send_from_directory(os.path.dirname(__file__), filename)
    # Cache static assets for 1 hour in the browser
    resp.headers['Cache-Control'] = 'public, max-age=3600'
    return resp

@app.route('/predict', methods=['POST'])
def predict():
    if not model:
        return jsonify({"error": "Model not loaded"}), 500
    try:
        data = request.json
        data_json = json.dumps(data, sort_keys=True)
        data_hash = hashlib.md5(data_json.encode()).hexdigest()
        prediction = cached_predict(data_hash, data_json)

        insights = []
        recommendations = []

        # Baseline
        healthy_data = data.copy()
        healthy_data['bmi'] = 22.5
        healthy_data['smoker'] = 'No'
        healthy_data['diabetic'] = 'No'
        healthy_data['bloodpressure'] = min(float(data.get('bloodpressure', 120)), 120.0)
        
        healthy_json = json.dumps(healthy_data, sort_keys=True)
        h_hash = hashlib.md5(healthy_json.encode()).hexdigest()
        healthy_pred = cached_predict(h_hash, healthy_json)
        
        diff = prediction - healthy_pred
        if diff > 500:
            insights.append(f"Your estimated claim is ${diff:,.2f} higher than a healthy baseline for your age and gender.")
            
        if data.get('smoker') == 'Yes':
            ns_data = data.copy()
            ns_data['smoker'] = 'No'
            ns_json = json.dumps(ns_data, sort_keys=True)
            ns_hash = hashlib.md5(ns_json.encode()).hexdigest()
            ns_pred = cached_predict(ns_hash, ns_json)
            savings = prediction - ns_pred
            if savings > 0:
                recommendations.append(f"Quitting smoking could reduce your claim by roughly ${savings:,.2f}.")
                
        if float(data.get('bmi', 0)) > 25:
            bmi_data = data.copy()
            bmi_data['bmi'] = 24.0
            b_json = json.dumps(bmi_data, sort_keys=True)
            b_hash = hashlib.md5(b_json.encode()).hexdigest()
            b_pred = cached_predict(b_hash, b_json)
            savings = prediction - b_pred
            if savings > 0:
                recommendations.append(f"Lowering your BMI to a healthy range could save you up to ${savings:,.2f}.")

        return jsonify({
            "prediction": prediction,
            "insights": insights,
            "recommendations": recommendations,
            "healthy_baseline": healthy_pred
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 400

@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "ok", "model_loaded": model is not None})

if __name__ == '__main__':
    # debug=False for production speed; use threaded for concurrent requests
    app.run(host='0.0.0.0', port=5000, debug=False, threaded=True)
