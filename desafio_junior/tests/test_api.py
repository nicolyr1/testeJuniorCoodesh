import requests

def test_api_products_list():
    url = "https://automationexercise.com/api/productsList"
    response = requests.get(url)

    assert response.status_code == 200

    data = response.json()

    assert "products" in data

    assert len(data["products"]) > 0

    primeiro_produto = data["products"][0]
    assert "name" in primeiro_produto
    assert "price" in primeiro_produto
