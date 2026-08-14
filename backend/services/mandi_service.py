def get_mandi_prices(crop: str, location: str):
    """
    Temporary mandi price data.
    We will replace this with live government/API data later.
    """

    prices = [
        {
            "market": "Tumakuru APMC",
            "crop": crop,
            "location": "Tumakuru",
            "price": 2800
        },
        {
            "market": "Bangalore APMC",
            "crop": crop,
            "location": "Bangalore",
            "price": 3200
        },
        {
            "market": "Kolar APMC",
            "crop": crop,
            "location": "Kolar",
            "price": 3000
        }
    ]

    return prices