import requests

# Test email
email_data = {"text": "Congratulations! You've won a free iPhone. Click here to claim: http://fakeapple.com"}
response = requests.post("http://127.0.0.1:5000/check_email", json=email_data)
print("Email check:", response.json())

# Test URL
url_data = {"url": "http://fakeapple.com"}
response = requests.post("http://127.0.0.1:5000/check_url", json=url_data)
print("URL check:", response.json())

# Test legitimate
email_data_leg = {"text": "Hi, how are you?"}
response = requests.post("http://127.0.0.1:5000/check_email", json=email_data_leg)
print("Legitimate email:", response.json())