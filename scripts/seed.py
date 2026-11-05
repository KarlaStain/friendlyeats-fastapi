"""Reemplaza los restaurantes de Firestore por los de esta lista.
Uso (con el emulador encendido):  python -m scripts.seed

PARA CAMBIAR RESTAURANTES O IMÁGENES: edita solo la lista RESTAURANTS.
Cada restaurante es un bloque { ... }. El campo "photoUrl" acepta:
  - un enlace:        "https://images.unsplash.com/photo-...?w=900"
  - una imagen local: "/static/img/pizza.svg"  (o tu propio archivo en static/img/)
"""
from app.core.firebase import get_db

db = get_db()

RESTAURANTS = [
    # ---------------- PUEBLA ----------------
    {
        "id": "la-casona-poblana",
        "name": "La Casona Poblana",
        "category": "Mexicana",
        "city": "Puebla",
        "price": 2,
        "photoUrl": "https://images.unsplash.com/photo-1504674900247-0877df9cc836?w=900",
        "avgRating": 4.8,
        "numRatings": 45,
    },
    {
        "id": "tacos-el-parian",
        "name": "Tacos El Parián",
        "category": "Tacos",
        "city": "Puebla",
        "price": 1,
        "photoUrl": "https://images.unsplash.com/photo-1551504734-5ee1c4a1479b?w=900",
        "avgRating": 4.6,
        "numRatings": 32,
    },
    {
        "id": "pizza-napoli",
        "name": "Pizza Napoli",
        "category": "Italiana",
        "city": "Puebla",
        "price": 2,
        "photoUrl": "https://images.unsplash.com/photo-1513104890138-7c749659a591?w=900",
        "avgRating": 4.5,
        "numRatings": 28,
    },
    {
        "id": "mole-y-tradicion",
        "name": "Mole y Tradición",
        "category": "Mexicana",
        "city": "Puebla",
        "price": 3,
        "photoUrl": "https://images.unsplash.com/photo-1547592180-85f173990554?w=900",
        "avgRating": 4.9,
        "numRatings": 51,
    },
    # ---------------- CHOLULA ----------------
    {
        "id": "sushi-house-cholula",
        "name": "Sushi House",
        "category": "Japonesa",
        "city": "Cholula",
        "price": 3,
        "photoUrl": "https://images.unsplash.com/photo-1579871494447-9811cf80d66c?w=900",
        "avgRating": 4.4,
        "numRatings": 24,
    },
    {
        "id": "la-italiana-cholula",
        "name": "La Italiana",
        "category": "Italiana",
        "city": "Cholula",
        "price": 2,
        "photoUrl": "https://images.unsplash.com/photo-1555396273-367ea4eb4db5?w=900",
        "avgRating": 4.7,
        "numRatings": 36,
    },
    {
        "id": "cafe-los-portales",
        "name": "Café Los Portales",
        "category": "Cafetería",
        "city": "Cholula",
        "price": 1,
        "photoUrl": "https://images.unsplash.com/photo-1509042239860-f550ce710b93?w=900",
        "avgRating": 4.5,
        "numRatings": 19,
    },
    # ---------------- ATLIXCO ----------------
    {
        "id": "parrilla-del-valle",
        "name": "Parrilla del Valle",
        "category": "Carnes",
        "city": "Atlixco",
        "price": 3,
        "photoUrl": "https://images.unsplash.com/photo-1555939594-58d7cb561ad1?w=900",
        "avgRating": 4.8,
        "numRatings": 40,
    },
    {
        "id": "antojitos-atlixquenos",
        "name": "Antojitos Atlixqueños",
        "category": "Mexicana",
        "city": "Atlixco",
        "price": 1,
        "photoUrl": "https://images.unsplash.com/photo-1565299624946-b28f40a0ae38?w=900",
        "avgRating": 4.6,
        "numRatings": 27,
    },
    # ---------------- TLAXCALA ----------------
    {
        "id": "mariscos-tlaxcala",
        "name": "Mariscos Tlaxcala",
        "category": "Mariscos",
        "city": "Tlaxcala",
        "price": 2,
        "photoUrl": "https://images.unsplash.com/photo-1559737558-2f5a35f4523b?w=900",
        "avgRating": 4.3,
        "numRatings": 22,
    },
    {
        "id": "barbacoa-don-tello",
        "name": "Barbacoa Don Tello",
        "category": "Tacos",
        "city": "Tlaxcala",
        "price": 1,
        "photoUrl": "https://commons.wikimedia.org/wiki/Special:FilePath/Asada_tacos.jpg?width=800",
        "avgRating": 4.5,
        "numRatings": 46,
    },
]


def main():
    collection = db.collection("restaurants")
    batch = db.batch()

    # 1) Borra los restaurantes anteriores
    for doc in collection.stream():
        batch.delete(doc.reference)

    # 2) Carga los de la lista (el "id" se usa como ID del documento)
    for restaurant in RESTAURANTS:
        data = {k: v for k, v in restaurant.items() if k != "id"}
        batch.set(collection.document(restaurant["id"]), data)

    batch.commit()
    print(f"¡Listo! Se cargaron {len(RESTAURANTS)} restaurantes.")


if __name__ == "__main__":
    main()