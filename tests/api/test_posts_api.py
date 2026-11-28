import pytest

BASE_URL = "https://jsonplaceholder.typicode.com"

@pytest.mark.api
def test_get_post_devuelve_200_y_datos(api_client):
    response = api_client.get(f"{BASE_URL}/posts/1", timeout=15)
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1
    assert "title" in data
    assert "body" in data

@pytest.mark.api
def test_post_crea_recurso_y_devuelve_201(api_client):
    payload = {
        "title": "Prueba automatizada",
        "body": "Contenido de prueba QA",
        "userId": 1
    }
    response = api_client.post(f"{BASE_URL}/posts", json=payload, timeout=15)
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == payload["title"]
    assert data["body"] == payload["body"]
    assert data["userId"] == payload["userId"]
    assert "id" in data

@pytest.mark.api
def test_delete_post_devuelve_200(api_client):
    response = api_client.delete(f"{BASE_URL}/posts/1", timeout=15)
    assert response.status_code == 200
