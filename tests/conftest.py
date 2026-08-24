import pytest
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


@pytest.fixture(scope="class")
def session():
    # одна сессия на класс, не создаём её в каждом тесте
    s = requests.Session()
    s.headers.update({"Content-Type": "application/json"})
    yield s
    s.close()


@pytest.fixture
def base_url():
    return BASE_URL
