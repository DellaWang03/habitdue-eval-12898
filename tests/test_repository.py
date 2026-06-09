from habitboard.repository import filter_habits


def test_combines_search_and_status_filters():
    results = filter_habits(q="review", status="active")

    assert results == []


def test_combines_search_and_tag_filters():
    results = filter_habits(q="ava", tag="learning")

    assert [habit.name for habit in results] == ["Code kata", "Read fiction"]


def test_status_and_tag_filters_still_work_without_search():
    results = filter_habits(status="active", tag="health")

    assert [habit.name for habit in results] == ["Evening walk", "Hydration check", "Stretch break"]


def test_combines_search_status_and_tag_filters():
    results = filter_habits(q="ava", status="active", tag="work")

    assert [habit.name for habit in results] == ["Morning planning", "Code kata"]
