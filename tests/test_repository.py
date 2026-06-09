from datetime import date, timedelta

from habitboard.models import Habit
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


def test_filter_by_due_status_overdue():
    results = filter_habits(due_status="overdue")
    assert all(h.due_status == "overdue" for h in results)
    assert len(results) > 0


def test_filter_by_due_status_today():
    results = filter_habits(due_status="today")
    assert all(h.due_status == "today" for h in results)
    assert len(results) > 0


def test_filter_by_due_status_upcoming():
    results = filter_habits(due_status="upcoming")
    assert all(h.due_status == "upcoming" for h in results)
    assert len(results) > 0


def test_filter_by_due_status_none():
    results = filter_habits(due_status="none")
    assert all(h.due_status == "none" for h in results)
    assert len(results) > 0


def test_filter_due_status_combined_with_status():
    results = filter_habits(status="active", due_status="overdue")
    assert all(h.status == "active" and h.due_status == "overdue" for h in results)


def test_habit_next_due_computation():
    h = Habit(99, "Test", "X", "active", (), 0, "", 3, date(2024, 1, 1))
    assert h.next_due == date(2024, 1, 4)


def test_habit_due_status_none_when_no_frequency():
    h = Habit(99, "Test", "X", "active", (), 0, "", None, None)
    assert h.due_status == "none"
    assert h.next_due is None
