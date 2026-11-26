import requests

url = "https://jsonplaceholder.typicode.com/posts/1"

try:
    response = requests.get(url, timeout=10)

    print("Status Code:", response.status_code)
    print("Response:", response.json())

except requests.exceptions.RequestException as e:
    print("API request failed:", e)