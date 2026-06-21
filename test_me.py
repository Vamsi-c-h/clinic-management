import requests

token = "PASTE_YOUR_TOKEN_HERE"

headers = {
    "Authorization": f"Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJ2YW1zaUB0ZXN0LmNvbSIsImV4cCI6MTc4MTk0NTM1MX0.3sr_cbqM-jGlORqDTq34B8pYYUJPg_l4HqugLa_7R8E"
}

response = requests.get(
    "http://127.0.0.1:8000/auth/me",
    headers=headers
)

print(response.status_code)
print(response.json())

import requests

token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJ2YW1zaUB0ZXN0LmNvbSIsImV4cCI6MTc4MTk0NTM1MX0.3sr_cbqM-jGlORqDTq34B8pYYUJPg_l4HqugLa_7R8E"

headers = {
    "Authorization": f"Bearer {token}"
}

response = requests.get(
    "http://127.0.0.1:8000/dashboard/",
    headers=headers
)

print(response.status_code)
print(response.json())