from app.app import create_app


def test_health_endpoint():
    app = create_app(initialize_database=False)

    client = app.test_client()

    response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}

def test_create_note(monkeypatch):
    app = create_app(initialize_database=False)
    client = app.test_client()

    # Mock the database operation
    def fake_create_note(content):
        return {
            "id": 1,
            "content": content
        }

    monkeypatch.setattr(
        "app.routers.notes.create_note",
        fake_create_note
    )

    response = client.post(
        "/notes",
        json={"content": "Learning Docker"}
    )

    assert response.status_code == 201
    assert response.get_json() == {
        "id": 1,
        "content": "Learning Docker"
    }


def test_reject_empty_note():
    app = create_app(initialize_database=False)
    client = app.test_client()

    response = client.post(
        "/notes",
        json={"content": ""}
    )

    assert response.status_code == 400
    assert response.get_json() == {
        "error": "Content is required."
    }

def test_reject_missing_content():
    app = create_app(initialize_database=False)
    client = app.test_client()

    response = client.post(
        "/notes",
        json={}
    )

    assert response.status_code == 400
    assert response.get_json() == {
        "error": "Content is required."
    }


def test_reject_invalid_json():
    app = create_app(initialize_database=False)
    client = app.test_client()

    response = client.post(
        "/notes",
        data='{"content": "Learning Docker"',
        content_type="application/json"
    )

    assert response.status_code == 400
    assert response.get_json() == {
        "error": "Request body must be valid JSON."
    }

def test_reject_invalid_content_type():
    app = create_app(initialize_database=False)
    client = app.test_client()

    response = client.post(
        "/notes",
        json={"content": 12345}
    )

    assert response.status_code == 400
    assert response.get_json() == {
        "error": "Content is required."
    }