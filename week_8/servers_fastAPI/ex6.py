import requests

response = requests.get('https://jsonplaceholder.typicode.com/users/1')

if int(response.status_code) < 300:
    data = response.json()

print(f"Name: {data.get('name').title()}")
print(f"Email: {data.get('email')}")
print(f"City: {data.get('address').get('city')}")