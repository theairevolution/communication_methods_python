import sseclient
import requests

response = requests.get("http://localhost:8001/events", stream=True)
client = sseclient.SSEClient(response)

for event in client.events():
    print(event.data)