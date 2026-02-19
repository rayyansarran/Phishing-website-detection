# 🛡️ Intelligent Phishing Website Detection Platform
### Integrating Machine Learning with URL & Behavioral Analysis for Proactive Cybersecurity

---

## 📌 Overview

The Intelligent Phishing Website Detection Platform is a full-stack cybersecurity solution that detects phishing websites using a hybrid approach:

- 🔎 URL-based static analysis
- 🧠 Behavioral dynamic analysis
- 🤖 Machine Learning classification
- 📊 Probability-based risk scoring

Unlike traditional blacklist-based systems, this platform uses predictive modeling to detect zero-day phishing attacks.

---

## 🚀 Features

- URL structure analysis (length, IP usage, special characters, entropy)
- Domain intelligence (WHOIS lookup, domain age, HTTPS verification)
- Behavioral inspection (redirects, iframes, scripts, hidden forms)
- Machine Learning prediction (Random Forest)
- Probability-based phishing risk score
- REST API endpoint (`/predict`)
- Clean web interface for user interaction
- Modular and scalable architecture

---

## 🏗️ System Architecture

User → Web Interface → Flask Backend  
                             ↓  
                Feature Extraction Engine  
                             ↓  
                Machine Learning Model  
                             ↓  
                Risk Score + Classification  

---

## 🧠 Machine Learning Model

- Algorithm: Random Forest Classifier
- Dataset:
  - Phishing URLs (PhishTank / OpenPhish)
  - Legitimate URLs (Top domain lists)
- Evaluation Metrics:
  - Accuracy
  - Precision
  - Recall
  - F1 Score
  - ROC-AUC

Model Output:
- Classification: Safe / Phishing
- Probability Score
- Risk Level

---

## 📂 Project Structure

phishing-platform/
│
├── dataset/
│ └── phishing_dataset.csv
│
├── ml_model/
│ └── train_model.py
│ └── phishing_model.pkl
│ └── feature_extraction.py
├── app.py
│
├── templates/
│ └── index.html
│
├── static/
│ ├── style.css
│ └── script.js
│
├── requirements.txt
└── README.md


---

## ⚙️ Installation & Setup

### 1️⃣ Clone Repository

git clone https://github.com/rayyansarran/phishing-website-detection.git
cd phishing-website-detection


### 2️⃣ Create Virtual Environment

python -m venv venv


Activate:

Windows:
venv\Scripts\activate


Mac/Linux:
source venv/bin/activate


### 3️⃣ Install Dependencies

pip install -r requirements.txt


### 4️⃣ Train Model (Optional)

python train_model.py


This generates:

model/phishing_model.pkl


### 5️⃣ Run Application

python app.py


Open in browser:

http://127.0.0.1:5000


---

## 📡 API Usage

### Endpoint

POST `/predict`

### Request Body

{
"url": "http://example.com"
}


### Response

{
"status": "Phishing",
"risk_score": 92,
"probability": 0.92
}


---

## 🔍 Feature Extraction

### URL-Based Features
- URL length
- Presence of IP address
- Number of subdomains
- Suspicious keywords
- HTTPS usage
- Special characters (@, -, //)
- Entropy calculation

### Behavioral Features
- Redirect count
- iFrame detection
- JavaScript obfuscation
- Hidden forms
- External resource loading
- SSL certificate validation

---

## 📊 Risk Scoring Logic

| Probability | Risk Level |
|------------|------------|
| 0–30%      | Safe       |
| 31–60%     | Suspicious |
| 61–100%    | Phishing   |

---

## 🔐 Security Considerations

- Input validation & sanitization
- Timeout handling for external requests
- Rate limiting (recommended for production)
- HTTPS enforcement
- Logging for audit analysis

---

## 🌍 Deployment Options

Backend:
- Render
- Railway
- AWS EC2
- DigitalOcean

Frontend:
- Vercel
- Netlify

---

## 📈 Future Enhancements

- SHAP-based explainable AI
- Deep Learning (LSTM for URL sequences)
- Browser Extension integration
- Real-time threat intelligence feed
- Admin analytics dashboard

---

## 👨‍💻 Author

Rayyan Sarran  
B.E. Computer Science & Engineering  
Cybersecurity & Machine Learning Enthusiast  

---

## 📜 License

This project is for educational and research purposes only.  

Use responsibly and ethically.
