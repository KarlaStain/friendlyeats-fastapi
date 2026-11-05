API = "/api/v1/restaurants"
VALID = {"name": "Restaurante Test", "category": "Mexicana", "city": "Puebla", "price": 2}


def test_health(client):
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}


def test_create_restaurant(client):
    r = client.post(API, json=VALID)
    assert r.status_code == 201
    body = r.json()
    assert body["name"] == "Restaurante Test"
    assert body["id"]
    assert body["avgRating"] == 0 and body["numRatings"] == 0


def test_invalid_price(client):
    assert client.post(API, json={**VALID, "price": 10}).status_code == 422


def test_invalid_fields(client):
    assert client.post(API, json={**VALID, "name": ""}).status_code == 422
    assert client.post(API, json={**VALID, "photoUrl": "no-es-url"}).status_code == 422
    assert client.post(API, json={"name": "x"}).status_code == 422


def test_get_and_404(client):
    rid = client.post(API, json=VALID).json()["id"]
    assert client.get(f"{API}/{rid}").json()["city"] == "Puebla"
    assert client.get(f"{API}/no-existe").status_code == 404


def test_list_and_filters(client):
    client.post(API, json=VALID)
    client.post(API, json={**VALID, "name": "Pizza", "category": "Pizza", "city": "Cholula", "price": 1})
    assert len(client.get(API).json()) == 2
    assert len(client.get(API, params={"city": "Cholula"}).json()) == 1
    assert len(client.get(API, params={"category": "Mexicana"}).json()) == 1
    assert len(client.get(API, params={"price": 1}).json()) == 1
    assert client.get(API, params={"price": 9}).status_code == 422
    assert client.get(API, params={"order_by": "otro"}).status_code == 400


def test_update(client):
    rid = client.post(API, json=VALID).json()["id"]
    r = client.patch(f"{API}/{rid}", json={"name": "Nuevo nombre"})
    assert r.status_code == 200
    assert r.json()["name"] == "Nuevo nombre"
    assert r.json()["city"] == "Puebla"  # lo no enviado no cambia
    assert client.patch(f"{API}/{rid}", json={}).status_code == 400
    assert client.patch(f"{API}/no-existe", json={"name": "x"}).status_code == 404
    assert client.patch(f"{API}/{rid}", json={"price": 5}).status_code == 422


def test_delete(client):
    rid = client.post(API, json=VALID).json()["id"]
    assert client.delete(f"{API}/{rid}").status_code == 204
    assert client.delete(f"{API}/{rid}").status_code == 404
    assert client.get(f"{API}/{rid}").status_code == 404


def test_html_views(client):
    rid = client.post(API, json=VALID).json()["id"]
    assert "Restaurante Test" in client.get("/").text
    assert client.get("/restaurants/new").status_code == 200
    assert "Restaurante Test" in client.get(f"/restaurants/{rid}").text
    assert client.get(f"/restaurants/{rid}/edit").status_code == 200
