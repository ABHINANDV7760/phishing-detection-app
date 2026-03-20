from flask import Flask, request, jsonify
import pickle
import re
import os

app = Flask(__name__)

# Get the directory of the script
script_dir = os.path.dirname(os.path.abspath(__file__))

# Load the model and vectorizer
model_path = os.path.join(script_dir, "model.pkl")
vectorizer_path = os.path.join(script_dir, "vectorizer.pkl")

model = pickle.load(open(model_path, "rb"))
vectorizer = pickle.load(open(vectorizer_path, "rb"))

def predict_phishing(text):
    text_vectorized = vectorizer.transform([text])
    prediction = model.predict(text_vectorized)
    return "Phishing" if prediction[0] == 1 else "Legitimate"

def check_url_phishing(url):
    # Simple heuristics for URL phishing detection
    score = 0
    if '@' in url:
        score += 1
    if '-' in url:
        score += 1
    if url.count('.') > 2:
        score += 1
    if len(url) > 75:
        score += 1
    if 'http' not in url.lower():
        score += 1
    # Check for suspicious words
    suspicious_words = ['login', 'bank', 'secure', 'account', 'verify', 'update']
    for word in suspicious_words:
        if word in url.lower():
            score += 1
    if score >= 3:
        return "Phishing"
    else:
        return "Legitimate"

@app.route('/check_email', methods=['POST'])
def check_email():
    data = request.get_json()
    email_text = data.get('text', '')
    result = predict_phishing(email_text)
    return jsonify({'result': result})

@app.route('/check_url', methods=['POST'])
def check_url():
    data = request.get_json()
    url = data.get('url', '')
    result = check_url_phishing(url)
    return jsonify({'result': result})

if __name__ == '__main__':
    app.run(debug=True)