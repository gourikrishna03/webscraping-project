import requests
from bs4 import BeautifulSoup
import pandas as pd
url = "https://quotes.toscrape.com/"
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

quotes = soup.find_all("span", class_="text")
authors = soup.find_all("small", class_="author")

for quote, author in zip(quotes, authors):
    print(f"{quote.text} — {author.text}")
    

   

data = {"Quote": [q.text for q in quotes],
        "Author": [a.text for a in authors]}

df = pd.DataFrame(data)
df.to_csv("quotes.csv", index=False)

print("Saved data to quotes.csv ✅")