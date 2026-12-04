
import requests
from bs4 import BeautifulSoup

# Website URL
url = "https://quotes.toscrape.com/"

# Send request
response = requests.get(url)

# Check website response
if response.status_code == 200:

    soup = BeautifulSoup(response.text, "html.parser")

    print("===== WEB SCRAPER =====")
    print("\nHEADLINES & QUOTES\n")

    # Extract quotes
    quotes = soup.find_all("span", class_="text")

    for i, quote in enumerate(quotes, start=1):
        print(f"{i}. {quote.text}")

    # Extract authors
    authors = soup.find_all("small", class_="author")

    print("\n===== AUTHORS =====")

    for author in authors:
        print("-", author.text)

else:
    print("Unable to access website!")
