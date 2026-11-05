import re
import unicodedata

from google.cloud.firestore_v1.base_query import FieldFilter

from app.core.firebase import get_db
from app.domain.models import RESTAURANTS_COLLECTION


class RestaurantRepository:
    """Único lugar de la app que accede a Firestore."""

    def __init__(self, db=None):
        self.collection = (db or get_db()).collection(RESTAURANTS_COLLECTION)

    @staticmethod
    def _slug(text: str) -> str:
        text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
        return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-") or "restaurante"

    def create(self, data: dict) -> dict:
        base = self._slug(data["name"])
        doc_id, n = base, 2
        while self.collection.document(doc_id).get().exists:
            doc_id = f"{base}-{n}"
            n += 1
        data = {"avgRating": 0, "numRatings": 0, **data}
        self.collection.document(doc_id).set(data)
        return {**data, "id": doc_id}

    def get(self, restaurant_id: str) -> dict | None:
        doc = self.collection.document(restaurant_id).get()
        if not doc.exists:
            return None
        return doc.to_dict() | {"id": doc.id}

    def list(self, category=None, city=None, price=None, order_by="name",
             limit=20, start_after=None) -> list[dict]:
        query = self.collection
        if category:
            query = query.where(filter=FieldFilter("category", "==", category))
        if city:
            query = query.where(filter=FieldFilter("city", "==", city))
        if price:
            query = query.where(filter=FieldFilter("price", "==", price))
        items = [doc.to_dict() | {"id": doc.id} for doc in query.stream()]

        if order_by == "avgRating":
            items.sort(key=lambda r: r.get("avgRating", 0), reverse=True)
        else:
            items.sort(key=lambda r: str(r.get("name", "")).lower())

        if start_after:
            ids = [r["id"] for r in items]
            if start_after in ids:
                items = items[ids.index(start_after) + 1:]
        return items[:limit]

    def update(self, restaurant_id: str, data: dict) -> dict | None:
        ref = self.collection.document(restaurant_id)
        if not ref.get().exists:
            return None
        ref.update(data)
        return self.get(restaurant_id)

    def delete(self, restaurant_id: str) -> bool:
        ref = self.collection.document(restaurant_id)
        if not ref.get().exists:
            return False
        ref.delete()
        return True