def test_categories_are_split_into_pages(client):
    first = client.get("/categories/?per_page=6")
    second = client.get("/categories/?per_page=6&page=2")
    assert first.status_code == second.status_code == 200
    assert "Books and literature" in first.text
    assert "Books and literature" not in second.text


def test_category_lives_from_creation_to_deletion(client):
    created = client.post("/categories/new", data={"name": "Maps"})
    assert created.status_code == 302
    category = next(
        c for c in client.get("/categories/api/").json if c["name"] == "Maps"
    )
    url = f"/categories/{category['id']}"

    client.post(f"{url}/edit", data={"name": "Old maps", "description": "Paper"})
    assert "Old maps" in client.get(url).text

    client.post(f"{url}/delete")
    assert client.get(url).status_code == 404


def test_category_needs_a_name(client):
    before = client.get("/categories/api/").json
    response = client.post("/categories/new", data={"name": ""})
    assert "Name is required!" in response.text
    assert client.get("/categories/api/").json == before
