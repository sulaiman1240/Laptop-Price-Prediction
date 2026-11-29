"""Simulated price prediction. A trained model will replace this in the final project."""

BASE_PRICE = 150
PRICE_PER_RAM_GB = 45
PRICE_PER_STORAGE_GB = 0.25
TYPE_EXTRA = {
    "Netbook": 0,
    "Notebook": 100,
    "2 in 1 Convertible": 300,
    "Ultrabook": 450,
    "Gaming": 550,
    "Workstation": 800,
}


def predict_price(laptop_type, ram_gb, storage_gb):
    """Return a simulated price in euros using fixed rules."""
    price = (
        BASE_PRICE
        + ram_gb * PRICE_PER_RAM_GB
        + storage_gb * PRICE_PER_STORAGE_GB
        + TYPE_EXTRA.get(laptop_type, 100)
    )
    return round(price, 2)
