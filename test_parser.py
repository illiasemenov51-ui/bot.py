from services.aggregator import collect

filters = {
    "city": "warszawa",
    "rooms": "2",
    "price": "4000"
}

results = collect(filters)

for r in results:
    print(r.title, r.price, r.url)
