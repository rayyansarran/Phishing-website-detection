from flask import Flask, render_template, request, jsonify
import joblib
import os
import numpy as np
from datetime import datetime
from flask_sqlalchemy import SQLAlchemy
from ml_model import feature_extraction

app = Flask(__name__)
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'phishing_logs.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Load Model
basedir = os.path.abspath(os.path.dirname(__file__))
model_path = os.path.join(basedir, 'ml_model', 'phishing_model.pkl')
try:
    model = joblib.load(model_path)
    print(f"Model loaded successfully from {model_path}")
except Exception as e:
    print(f"Error loading model: {e}")
    model = None

# Database Model
class ScanLog(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    url = db.Column(db.String(500), nullable=False)
    prediction = db.Column(db.String(20), nullable=False) # 'Safe' or 'Phishing'
    confidence = db.Column(db.Float, nullable=False)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'url': self.url,
            'prediction': self.prediction,
            'confidence': self.confidence,
            'timestamp': self.timestamp.isoformat()
        }

# Initialize DB
with app.app_context():
    db.create_all()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if not model:
        return jsonify({'error': 'Model not loaded'}), 500
    
    data = request.json
    url = data.get('url', '')
    if not url:
        return jsonify({'error': 'No URL provided'}), 400

    try:
        # Extract features
        features = feature_extraction.extract_features(url)
        # Reshape for prediction
        features_array = np.array(features).reshape(1, -1)
        
        # Predict
        prediction = model.predict(features_array)[0]
        probability = model.predict_proba(features_array)[0][1] # Prob of class 1 (Phishing)
        
        result = "Phishing" if prediction == 1 else "Safe"
        confidence = probability if prediction == 1 else 1 - probability
        
        # Log to DB
        log = ScanLog(url=url, prediction=result, confidence=confidence)
        db.session.add(log)
        db.session.commit()
        
        return jsonify({
            'url': url,
            'result': result,
            'confidence': round(confidence * 100, 2),
            'features': features
        })

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

@app.route('/api/stats')
def stats():
    total_scans = ScanLog.query.count()
    phishing_count = ScanLog.query.filter_by(prediction='Phishing').count()
    safe_count = ScanLog.query.filter_by(prediction='Safe').count()
    
    recent_scans = ScanLog.query.order_by(ScanLog.timestamp.desc()).limit(10).all()
    recent_scans_data = [scan.to_dict() for scan in recent_scans]
    
    return jsonify({
        'total': total_scans,
        'phishing': phishing_count,
        'safe': safe_count,
        'recent': recent_scans_data
    })

if __name__ == '__main__':
    app.run(debug=True)
