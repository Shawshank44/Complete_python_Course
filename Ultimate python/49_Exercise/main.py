# News api using python requests module :
import requests
import json

query = input("What type of news are you interested in ? ")

url = f"https://newsapi.org/v2/top-headlines?country=US&category={query}&apiKey=e2c390c720a748d1a885e95ae17ffb71"

r = requests.get(url)

news = json.loads(r.text)

for article in news["articles"]:
	print(article["title"])
	print(article["description"])
	print("--------------------------------------------------------------")
