import pytest

ITEMS = {
    "categories": ({"name": "Maps"}, {"name": "Old maps"}),
    "products": ({"name": "Globe", "price": 30}, {"name": "Big globe"}),
    "users": (
        {"username": "Dan", "email": "dan@example.com"},
        {"username": "Daniel", "email": "daniel@example.com"},
    ),
}


@pytest.mark.parametrize("resource", ITEMS)
def test_create_read_update_delete(client, resource):
    new, changes = ITEMS[resource]
    created = client.post(f"/api/{resource}/", json=new)
    assert created.status_code == 201
    url = f"/api/{resource}/{created.json['id']}"
    assert new.items() <= client.get(url).json.items()

    assert changes.items() <= client.put(url, json=changes).json.items()
    assert client.delete(url).status_code == 204
    assert client.get(url).status_code == 404


@pytest.mark.parametrize("resource", ITEMS)
def test_missing_item_is_404(client, resource):
    url = f"/api/{resource}/99999"
    assert client.get(url).status_code == 404
    assert client.put(url, json=ITEMS[resource][1]).status_code == 404
    assert client.delete(url).status_code == 404


def test_wrong_data_is_400(client):
    assert client.post("/api/categories/", json={}).status_code == 400
    bad_price = {"name": "Globe", "price": -1}
    assert client.post("/api/products/", json=bad_price).status_code == 400


def test_same_email_twice_is_409(client):
    user = ITEMS["users"][0]
    assert client.post("/api/users/", json=user).status_code == 201
    assert client.post("/api/users/", json=user).status_code == 409
    assert client.get("/api/users/").status_code == 200


def test_stats_count_the_seed_data(client):
    data = client.get("/api/stats").json["data"]
    assert (data["products_count"], data["users_count"]) == (8, 3)
