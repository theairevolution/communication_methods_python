import requests

r = requests.get("http://localhost:8001/stream", stream=True)

for chunk in r.iter_lines():
    print(chunk)