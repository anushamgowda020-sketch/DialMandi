from fastapi import FastAPI
from backend.services.mandi_service import get_mandi_prices

app = FastAPI(
    title="DialMandi",
    description="Voice-based market price advisor for farmers",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to DialMandi",
        "status": "running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


@app.get("/mandi-prices")
def mandi_prices(crop: str, location: str):
    prices = get_mandi_prices(crop, location)

    return {
        "crop": crop,
        "location": location,
        "prices": prices
    }
@app.get("/best-market")
def best_market(crop: str, location: str):

    prices = get_mandi_prices(crop, location)

    if not prices:
        return {
            "crop": crop,
            "location": location,
            "message": "No market prices found"
        }

    best = max(prices, key=lambda x: x["price"])
    lowest = min(prices, key=lambda x: x["price"])

    difference = best["price"] - lowest["price"]

    return {
        "crop": crop,
        "location": location,
        "best_market": best["market"],
        "best_price": best["price"],
        "lowest_market": lowest["market"],
        "lowest_price": lowest["price"],
        "price_difference": difference,
        "message": f"Sell at {best['market']} for the highest price of ₹{best['price']}"
    }