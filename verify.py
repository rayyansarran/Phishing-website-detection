import requests
import json
import time

BASE_URL = "http://127.0.0.1:5000"

def test_home():
    try:
        response = requests.get(BASE_URL)
        print(f"Home Page: {response.status_code}")
        if response.status_code == 200:
            print("Home page accessible.")
        else:
            print("Home page failed.")
    except Exception as e:
        print(f"Home page error: {e}")

def test_predict(url, description):
    try:
        payload = {"url": url}
        response = requests.post(f"{BASE_URL}/predict", json=payload)
        print(f"Prediction for {description} ({url}): {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            print(f"Result: {data['result']}, Confidence: {data['confidence']}%")
            print(f"Features: {data['features']}")
        else:
            print(f"Prediction failed: {response.text}")
    except Exception as e:
        print(f"Prediction error: {e}")

def test_stats():
    try:
        response = requests.get(f"{BASE_URL}/api/stats")
        print(f"Stats Page: {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            print(f"Total Scans: {data['total']}")
            print(f"Phishing: {data['phishing']}")
            print(f"Safe: {data['safe']}")
            print(f"Recent Scans: {len(data['recent'])}")
        else:
            print("Stats page failed.")
    except Exception as e:
        print(f"Stats error: {e}")

if __name__ == "__main__":
    print("Waiting for server to start...")
    time.sleep(3) # Give server a moment
    
    print("\n--- Testing Home Page ---")
    test_home()
    
    print("\n--- Testing Prediction (Safe) ---")
    test_predict("https://www.google.com", "Safe URL")
    
    print("\n--- Testing Prediction (Phishing) ---")
    # A URL with IP and other suspicious patterns
    test_predict("http://192.168.1.1/login.php?update=true", "Phishing URL")
    
    print("\n--- Testing Stats ---")
    test_stats()
