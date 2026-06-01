import requests

respunse = requests.get("http://localhost:8000/items/5")

print(respunse.status_code)
print(respunse.json())