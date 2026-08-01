import requests

url = "http://localhost:5000/api/v1/ai/analyze"
headers = {"Content-Type": "application/json"}
data = {"symptoms": ["headache"]}

try:
    response = requests.post(url, json=data)
    print(f"Status Code: {response.status_code}")
    print(f"Response Body: {response.text}")
except Exception as e:
    print(f"Error: {e}")
