import requests
from bs4 import BeautifulSoup

from app.scraper.cleaner import clean_text
from app.ingestion.chunker import chunk_text
from app.ingestion.embedder import get_embeddings



url = "https://www.jiit.ac.in"

response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

for tag in soup(["script", "style", "noscript"]):
    tag.decompose()

text = soup.get_text(separator="\n", strip=True)

cleaned_text = clean_text(text)

with open("data/raw/jiit_homepage.txt", "w", encoding="utf-8") as file:
    file.write(cleaned_text)

print("Saved Successfully!")

chunks = chunk_text(cleaned_text)

print(f"Total Chunks: {len(chunks)}")
print(chunks[0])
embeddings = get_embeddings(chunks)

print(embeddings.shape)