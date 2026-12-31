
import pytest
import sys
import os

sys.path.insert(
    0,
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..")
    )
)

from app import app, books

@pytest.fixture
def client():
    books.clear()
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client

    books.clear()


def test_home(client):
    response = client.get("/")
    assert response.status_code == 200


def test_add_book(client):
    response = client.post(
        "/add",
        data={
            "title": "Python",
            "author": "John"
        }
    )

    assert response.status_code == 302
    assert len(books) == 1


def test_search_book(client):
    books.append({
        "title": "Python",
        "author": "John"
    })

    response = client.get("/?search=Python")

    assert response.status_code == 200
    assert b"Python" in response.data


def test_delete_book(client):
    books.append({
        "title": "Java",
        "author": "David"
    })

    response = client.get("/delete/0")

    assert response.status_code == 302
    assert len(books) == 0
