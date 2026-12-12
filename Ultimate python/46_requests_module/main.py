'''
The requests module in Python is a popular third-party library used to send HTTP requests and communicate with websites, APIs, and web servers.

Install requests - pip install requests


Common HTTP methods :
GET : Retrieve data from a server
POST : Send data to a server
PUT : Update existing data
PATCH : Partially update data
DELETE : Delete data

'''
import requests # Import the module


# GET request - Fetch data from an API.
urlGet = "https://jsonplaceholder.typicode.com/users/1"

response = requests.get(urlGet)

print(response.status_code)
print(response.text)
print(response.json())

'''
Important response properties:
- response.status_code – HTTP status code (200, 404, 500, etc.).
- response.text – Response as a string.
- response.json() – Converts JSON response into a Python object.
- response.headers – Response headers.
- response.url – Final URL after redirects.

'''

# POST request - Send data to a server.
urlPost = "https://jsonplaceholder.typicode.com/posts"
data = {
    "title": "Python",
    "body": "Learning requests module",
    "userId": 1
}
response = requests.post(urlPost, json=data)
print(response.status_code)
print(response.json())

# Query parameters - url query parameters
urlQuery = "https://jsonplaceholder.typicode.com/posts"
params = {
    "userId": 1
}
response = requests.get(urlQuery, params=params)
print(response.url)
print(response.json())


# Headers - Headers provide additional information with an HTTP request.
urlHeader = "https://jsonplaceholder.typicode.com/posts"
headers = {
    "Content-Type" : "application/json"
}

response = requests.get(urlHeader, headers=headers)
print(response.status_code)
print(response.headers)


# Error handling (best practice)
try:
	response = requests.get("https://jsonplaceholder.typicode.com/posts/1", timeout=10)
	response.raise_for_status()

	print(response.json())
except requests.exceptions.Timeout:
	print("request timed out")
except requests.exceptions.HTTPError as e :
	print("HTTP error:", e)
except requests.exceptions.RequestException as e :
	print("Request failed:", e)

'''
Other useful features
Timeout - requests.get(url, timeout=5)
Authentication - "requests.get(url, auth=(""user"", ""pass""))"
Cookies - response.cookies
Download file - response.content
Redirect history - response.history
SSL verification - requests.get(url, verify=True)

'''
