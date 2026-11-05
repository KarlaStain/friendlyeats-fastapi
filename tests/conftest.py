import itertools

import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.services.restaurant_service import RestaurantService, get_service


class FakeRepository:
    """Repositorio en memoria con la misma interfaz que RestaurantRepository.
    Permite correr las pruebas sin emulador ni credenciales."""

    def __init__(self):
        self.docs: dict[str, dict] = {}
        self._ids = itertools.count(1)

    def create(self, data):
        rid = f"r{next(self._ids)}"
        doc = {**data, "avgRating": 0, "numRatings": 0}
        self.docs[rid] = doc
        return {**doc, "id": rid}

    def get(self, rid):
        return {**self.docs[rid], "id": rid} if rid in self.docs else None

    def list(self, category=None, city=None, price=None, order_by="name", limit=20, start_after=None):
        items = [{**d, "id": i} for i, d in self.docs.items()
                 if (not category or d["category"] == category)
                 and (not city or d["city"] == city)
                 and (not price or d["price"] == price)]
        items.sort(key=lambda d: d[order_by], reverse=(order_by == "avgRating"))
        return items[:limit]

    def update(self, rid, data):
        if rid not in self.docs:
            return None
        self.docs[rid].update(data)
        return self.get(rid)

    def delete(self, rid):
        return self.docs.pop(rid, None) is not None


@pytest.fixture
def client():
    service = RestaurantService(repository=FakeRepository())
    app.dependency_overrides[get_service] = lambda: service
    yield TestClient(app)
    app.dependency_overrides.clear()
