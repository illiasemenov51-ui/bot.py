import requests
from bs4 import BeautifulSoup
from models.listing import Listing


def get_olx(filters):
    city = filters["city"].lower()
    rooms = filters["rooms"]

    url = f"https://www.olx.pl/nieruchomosci/mieszkania/wynajem/{city}/"

    headers = {
        "User-Agent": "Mozilla/5.0",
        "Accept-Language": "pl-PL,pl;q=0.9"
    }

    r = requests.get(url, headers=headers, timeout=10)
    soup = BeautifulSoup(r.text, "html.parser")

    results = []

    cards = soup.select("div[data-cy='l-card']")

    for card in cards[:5]:  # первые 5
        try:
            title = card.select_one("h6").text.strip()
            price = card.select_one("p[data-testid='ad-price']").text.strip()
            link = card.find("a")["href"]

            img_tag = card.find("img")
            image = img_tag["src"] if img_tag else None

            results.append(
                Listing(
                    title=title,
                    price=price,
                    city=filters["city"],
                    rooms=rooms,
                    image=image,
                    url=link,
                    source="OLX"
                )
            )
        except Exception:
            continue

    return results
