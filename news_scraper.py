import requests
from bs4 import BeautifulSoup


URL = "https://www.bbc.com/news"
FILE_NAME = "headlines.txt"


def fetch_html(url):
    try:
        response = requests.get(url)
        response.raise_for_status()  # check for request errors
        return response.text
    except requests.exceptions.RequestException as e:
        print("Error fetching the website:", e)
        return None


def parse_headlines(html):
    soup = BeautifulSoup(html, "html.parser")

    headlines = []

    # BBC headlines are usually in <h2> tags
    for h2 in soup.find_all("h2"):
        text = h2.get_text(strip=True)
        if text:  # avoid empty strings
            headlines.append(text)

    return headlines


def save_headlines(headlines):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        for i, headline in enumerate(headlines, start=1):
            file.write(f"{i}. {headline}\n")


def main():
    html = fetch_html(URL)

    if html:
        headlines = parse_headlines(html)

        if headlines:
            save_headlines(headlines)
            print(f"{len(headlines)} headlines saved to {FILE_NAME}")
        else:
            print("No headlines found.")
    else:
        print("Failed to retrieve webpage.")


if __name__ == "__main__":
    main()
