import pytest


@pytest.mark.parametrize(
    ("url", "text"),
    [
        ("/", "Welcome"),
        ("/about", "About This Project"),
        ("/products", "Product Catalog"),
        ("/products?category=Electronics", "Product Catalog"),
        ("/products?category=Unknown", "$0.00"),
        ("/products/1", "Product Details"),
        ("/docs/", "Swagger"),
        ("/docs/help", "API"),
        ("/swagger/", "swagger"),
        ("/static/style.css", "{"),
    ],
)
def test_page_opens(client, url, text):
    response = client.get(url)
    assert response.status_code == 200
    assert text in response.text


def test_product_detail_not_found(client):
    assert client.get("/products/999").status_code == 404
