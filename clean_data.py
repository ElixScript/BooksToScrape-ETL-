# ini untuk cleaning data 

RATING_MAP = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}

def transform_books(raw_books):
    cleaned = []

    for book in raw_books:
        cleaned.append({
            "book_title": book["book_title"],
            "book_price": float(book["book_price"].replace("Â£", "")),
            "book_rating": RATING_MAP.get(book["book_rating"], None),
            "book_availability": book["book_availability"]
        })

    return cleaned
