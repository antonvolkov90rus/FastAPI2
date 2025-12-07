import requests

response = requests.post(url='http://127.0.0.1:8000/api/v1/user',
                          json={"name": "user",
                                "email": "email@mail.com",
                                "password": 'password'}
                                )
print(response.status_code)
print(response.json())

response = requests.post(url='http://127.0.0.1:8000/api/v1/login',
                          json={"email": "email@mail.com",
                                "password": 'password'})
print(response.status_code)
print(response.json())

token = response.json()["token"]

response = requests.post(
    "http://127.0.0.1:8000/api/v1/advertisement",
    json={
  "title": "iPhone 15",
  "description": "Small scratches on the screen",
  "price": 10000
},
    headers={"x-token": token}
)
print(response.status_code)
print(response.json())


response = requests.get(
    "http://127.0.0.1:8000/api/v1/advertisement/1"
)
print(response.status_code)
print(response.json())

response = requests.delete(
    "http://127.0.0.1:8000/api/v1/advertisement/1",
    headers={"x-token": token}
)

print(response.status_code)
print(response.json())