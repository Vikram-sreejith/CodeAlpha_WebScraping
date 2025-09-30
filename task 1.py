import requests
from bs4 import BeautifulSoup
import pandas as pd

dataset_path = r"D:\vikram project\New folder\google_play_store.csv"

url = "http://quotes.toscrape.com/"
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

quotes_data = []
for quote_block in soup.find_all("div", class_="quote"):
    text = quote_block.find("span", class_="text").get_text(strip=True)
    author = quote_block.find("small", class_="author").get_text(strip=True)
    tags = [tag.get_text(strip=True) for tag in quote_block.find_all("a", class_="tag")]
    quotes_data.append({
        "Quote": text,
        "Author": author,
        "Tags": ", ".join(tags)
    })

df = pd.DataFrame(quotes_data)
df.to_csv(dataset_path, index=False, encoding="utf-8")

print(f"✅ Data scraped and saved as '{dataset_path}'")
print(df.head())