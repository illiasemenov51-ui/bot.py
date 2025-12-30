from models.listing import Listing

def get_otodom(filters):
    return [
        Listing(
            title="Otodom • Кавалерка",
            price="2600 PLN",
            city=filters["city"],
            rooms="1",
            image="https://via.placeholder.com/600x400",
            url="https://otodom.pl",
            source="Otodom"
        )
    ]
