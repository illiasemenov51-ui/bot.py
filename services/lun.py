from models.listing import Listing

def get_lun(filters):
    return [
        Listing(
            title="Lun • 3-комнатная квартира",
            price="18000 UAH",
            city=filters["city"],
            rooms="3",
            image="https://via.placeholder.com/600x400",
            url="https://lun.ua",
            source="Lun"
        )
    ]
