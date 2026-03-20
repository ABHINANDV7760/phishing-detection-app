# Phishing Detection Tool

This is an AI-based phishing detection tool that analyzes emails and URLs for potential phishing threats.

## Features

- **Email Detection**: Uses machine learning to classify email text as phishing or legitimate.
- **URL Detection**: Uses heuristic rules to check URLs for suspicious patterns.

## Mapped SDGs

- SDG 9: Industry, Innovation and Infrastructure
- SDG 16: Peace, Justice and Strong Institutions

## Installation

1. Ensure Python 3.7+ is installed.
2. Install dependencies: `pip install -r requirements.txt` (or use the virtual environment as set up).

## Usage

1. Train the model: Run `python model.py`
2. Start the app: `python app.py`
3. The app runs on http://127.0.0.1:5000

### API Endpoints

- **POST /check_email**: Check email text.
  - Body: `{"text": "email content here"}`
  - Response: `{"result": "Phishing" or "Legitimate"}`

- **POST /check_url**: Check URL.
  - Body: `{"url": "http://example.com"}`
  - Response: `{"result": "Phishing" or "Legitimate"}`

## Files

- `app.py`: Flask application
- `model.py`: Model training script
- `dataset.csv`: Training data
- `model.pkl`: Trained model
- `vectorizer.pkl`: TF-IDF vectorizer