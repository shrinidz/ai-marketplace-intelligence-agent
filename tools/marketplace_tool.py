def get_marketplace_prices(product_name: str):
    """
    Mock marketplace data.
    Later we'll replace this with APIs and web scraping.
    """

    return [
        {
            "marketplace": "Amazon",
            "price": 79999
        },
        {
            "marketplace": "Flipkart",
            "price": 78999
        },
        {
            "marketplace": "Reliance Digital",
            "price": 80499
        }
    ]