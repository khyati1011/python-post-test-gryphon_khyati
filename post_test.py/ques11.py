import requests
from bs4 import BeautifulSoup
import json
try:
    url = "https://quotes.toscrape.com/"
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")
    quotes_data = []
    quotes = soup.find_all("div", class_="quote")
    for quote in quotes:
        text = quote.find("span", class_="text").text
        author = quote.find("small", class_="author").text
        quotes_data.append({"text": text, "author": author})
        if author == "Albert Einstein":
            print("quote:", text)
    with open("quotes.json", "w") as file:
        json.dump(quotes_data, file, indent=4)
    print("total quotes:", len(quotes_data))
except Exception as e:
    print("error:", e)