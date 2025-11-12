import pytest
import time
from pages.form_page import FormPage
from tests.api.utils.api_client import APIClient  # This will work with pythonpath = .
BASE_URL = "https://jsonplaceholder.typicode.com"  # Demo API

@pytest.fixture
def api_client():
    return APIClient(BASE_URL)

@pytest.mark.api
def test_create_post_status_code(api_client):
    payload = {"title": "Test", "body": "Selenium + API", "userId": 1}
    start = time.time()
    response = api_client.post("posts", payload)
    duration = time.time() - start

    assert response.status_code == 201
    assert duration < 2.0  # Response time < 2s

@pytest.mark.api
def test_response_structure(api_client):
    response = api_client.post("posts", {"title": "foo", "body": "bar", "userId": 1})
    data = response.json()

    assert "id" in data
    assert data["title"] == "foo"
    assert isinstance(data["id"], int)