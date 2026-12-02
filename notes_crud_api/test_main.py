import sqlite3
import pytest
from fastapi.testclient import TestClient

import main

client = TestClient(main.app)


@pytest.fixture(autouse=True)
def use_temporary_database(tmp_path, monkeypatch):
    database_path = tmp_path / "test_notes.db"

    def test_connection():
        connection = sqlite3.connect(database_path)
        connection.row_factory = sqlite3.Row
        return connection

    # Make API endpoints use a fresh temporary database for each test.
    monkeypatch.setattr(main, "get_connection", test_connection)

    # Create the tables in that temporary database.
    connection = test_connection()
    cursor = connection.cursor()
    cursor.execute("""
        CREATE TABLE notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            content TEXT NOT NULL
        )
    """)
    cursor.execute("""
        CREATE TABLE messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            sender TEXT NOT NULL,
            message TEXT NOT NULL
        )
    """)
    connection.commit()
    connection.close()


def test_create_note():
    response = client.post(
        "/notes",
        json={"title": "Python", "content": "Learn FastAPI"}
    )
    assert response.status_code == 201
    assert response.json()["title"] == "Python"


def test_get_all_notes():
    client.post("/notes", json={"title": "Python", "content": "Learn coding"})
    response = client.get("/notes")
    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_note_by_id():
    created = client.post(
        "/notes",
        json={"title": "FastAPI", "content": "Create an API"}
    )
    note_id = created.json()["id"]
    response = client.get(f"/notes/{note_id}")
    assert response.status_code == 200
    assert response.json()["title"] == "FastAPI"


def test_update_note():
    created = client.post(
        "/notes",
        json={"title": "Old title", "content": "Old content"}
    )
    note_id = created.json()["id"]
    response = client.put(
        f"/notes/{note_id}",
        json={"title": "New title", "content": "New content"}
    )
    assert response.status_code == 200
    assert response.json()["message"] == "Note updated successfully"


def test_delete_note():
    created = client.post(
        "/notes",
        json={"title": "Remove me", "content": "Temporary note"}
    )
    note_id = created.json()["id"]
    response = client.delete(f"/notes/{note_id}")
    assert response.status_code == 200
    assert response.json()["message"] == "Note deleted successfully"


def test_note_not_found_returns_404():
    response = client.get("/notes/999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Note not found"


def test_empty_title_returns_validation_error():
    response = client.post(
        "/notes",
        json={"title": "", "content": "This should fail"}
    )
    assert response.status_code == 422


def test_store_chat_message():
    response = client.post(
        "/messages",
        json={"sender": "Laksh", "message": "Hello"}
    )
    assert response.status_code == 201
    assert response.json()["message"] == "Hello"
