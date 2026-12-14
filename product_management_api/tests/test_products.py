import pytest
from fastapi.testclient import TestClient
from main import app
from routers.products import products
import routers.products as product_router


@pytest.fixture(autouse = True)
def reset_products():
    products.clear()
    product_router.next_product_id = 1

    yield

    products.clear()
    product_router.next_product_id = 1

client = TestClient(app)

def test_create_product():
    response = client.post(
        "/products/",
        json = {
            "name" : "laptop",
            "description" : "gaming laptop",
            "price" : 500,
            "quantity" : 5
        }
    )

    assert response.status_code ==200

    data = response.json()

    assert data["name"] == "laptop"
    assert data["price"] == 500
    assert data["quantity"] == 5
    assert "id" in data


def test_create_product_with_invalid_price():
    response = client.post(
        "/products/",
        json={

        "name" : "laptop",
        "description" : "gaming laptop",
        "price" : -500,
        "quantity" : 5
    }

    )

    assert response.status_code == 422


def test_get_nonexitent_product():
    response = client.get("/products/777")

    assert response.status_code == 404




def test_update_product():


    response = client.post(
        "/products/",
        json={

        "name" : "laptop",
        "description" : "gaming laptop",
        "price" : 500,
        "quantity" : 5
    }

    )
    response = client.put(
        "/products/1",
        json = {
            "name" : "updated laptop",
            "description" : "new gaming laptop",
            "price" : 5757,
            "quantity": 7
        }
    )



    assert response.status_code == 200
    assert response.json()["name"] == "updated laptop"


def test_patch_product():

    response = client.post(
        "/products/",
        json={

        "name" : "updated laptop",
        "description" : "gaming laptop",
        "price" : 500,
        "quantity" : 5
    }
    )

    response = client.patch(
        "/products/1",
        json = {
            "price" : 10
        }
    )

    assert response.status_code  == 200
    assert response.json()["price"] == 10
    assert response.json()["name"] == "updated laptop"


def test_delete_product():

    response = client.post(
        "/products/",
        json={

        "name" : "laptop",
        "description" : "gaming laptop",
        "price" : 500,
        "quantity" : 5
    }
    )


    response = client.delete("/products/1")

    assert response.status_code == 200
    assert response.json()["message"] == "product deleted."

    get_response = client.get("/products/1")

    assert get_response.status_code == 404