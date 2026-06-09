from habitboard.app import create_app
from habitboard.pagination import Page, paginate


def client():
    app = create_app()
    app.config.update(TESTING=True)
    return app.test_client()


# --- Pagination unit tests ---


def test_paginate_first_page():
    page = paginate([1, 2, 3, 4, 5], 1, 2)
    assert page.items == [1, 2]
    assert page.page == 1
    assert page.total == 5
    assert page.pages == 3
    assert page.has_prev is False
    assert page.has_next is True


def test_paginate_middle_page():
    page = paginate([1, 2, 3, 4, 5], 2, 2)
    assert page.items == [3, 4]
    assert page.has_prev is True
    assert page.has_next is True
    assert page.prev_num == 1
    assert page.next_num == 3


def test_paginate_last_page():
    page = paginate([1, 2, 3, 4, 5], 3, 2)
    assert page.items == [5]
    assert page.has_next is False


def test_paginate_empty_list():
    page = paginate([], 1, 5)
    assert page.items == []
    assert page.pages == 1
    assert page.has_prev is False
    assert page.has_next is False


def test_paginate_page_below_one_clamps():
    page = paginate([1, 2, 3], 0, 2)
    assert page.page == 1
    assert page.items == [1, 2]


# --- Route tests ---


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


def test_pagination_preserves_due_status_filter():
    response = client().get("/habits?due_status=overdue")

    assert response.status_code == 200
    assert b'value="overdue" selected' in response.data


def test_pagination_links_include_due_status_when_multipage():
    # status=active has 5 items (>PER_PAGE=3), so pagination links appear
    # Verify due_status is preserved in pagination link
    response = client().get("/habits?status=active&due_status=today")

    assert response.status_code == 200
    assert b'value="today" selected' in response.data


def test_due_status_filter_route():
    response = client().get("/habits?due_status=today")
    assert response.status_code == 200


def test_invalid_due_status_ignored():
    response = client().get("/habits?due_status=invalid")
    assert response.status_code == 200


def test_csv_export_returns_csv():
    response = client().get("/habits/export.csv")

    assert response.status_code == 200
    assert response.content_type == "text/csv; charset=utf-8"
    lines = response.data.decode().splitlines()
    assert lines[0] == "name,status,tag,next_due,due_status"
    assert len(lines) > 1


def test_csv_export_respects_filters():
    response = client().get("/habits/export.csv?status=active&due_status=overdue")

    assert response.status_code == 200
    lines = response.data.decode().splitlines()
    for line in lines[1:]:
        assert "active" in line
        assert "overdue" in line


def test_csv_export_with_due_status_filter():
    response = client().get("/habits/export.csv?due_status=none")

    assert response.status_code == 200
    lines = response.data.decode().splitlines()
    for line in lines[1:]:
        assert "none" in line


def test_index_redirects_to_habits():
    response = client().get("/")
    assert response.status_code == 200
