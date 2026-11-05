"""Nombres de colección y campos ordenables (modelo del documento en Firestore).

restaurants/{id}: name, category, city, price (1-3), photoUrl, avgRating, numRatings
"""
RESTAURANTS_COLLECTION = "restaurants"
ORDER_FIELDS = ("name", "avgRating")
