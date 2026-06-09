from habitboard.app import create_app


def client():
    app = create_app()
    app.config.update(TESTING=True)
    return app.test_client()


def test_pagination_preserves_active_filters():
    response = client().get("/habits?status=active")

    assert response.status_code == 200
    assert b"/habits?page=2&amp;status=active" in response.data


def test_pagination_preserves_search_and_status_without_empty_params():
    response = client().get("/habits?q=a&status=active")

    assert response.status_code == 200
    assert b"page=2" in response.data
    assert b"q=a" in response.data
    assert b"status=active" in response.data
    assert b"tag=" not in response.data


def test_empty_state_mentions_filters():
    response = client().get("/habits?q=review&status=active")

    assert response.status_code == 200
    assert b"No habits match the current filters." in response.data
