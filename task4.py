try:
    import requests
except ImportError:
    import urllib.request

from bs4 import BeautifulSoup
import pandas as pd

url = "http://books.toscrape.com/"

if 'requests' in globals() and requests is not None:
    response = requests.get(url)
    html = response.text
else:
    with urllib.request.urlopen(url) as response:
        html = response.read().decode('utf-8')

soup = BeautifulSoup(html, "html.parser")

products = []

for book in soup.find_all("article", class_="product_pod"):
    name = book.h3.a["title"]
    
    price = book.find("p", class_="price_color").text
    
    rating = book.p["class"][1]

    products.append({
        "Name": name,
        "Price": price,
        "Rating": rating
    })

df = pd.DataFrame(products)

df.to_csv("products.csv", index=False)

print("Data saved successfully to products.csv")
print(df.head())