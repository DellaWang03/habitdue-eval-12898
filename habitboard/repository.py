from datetime import date, timedelta

from .models import Habit


today = date.today()

HABITS = [
    Habit(1, "Morning planning", "Ava", "active", ("work", "focus"), 18, "Plan the top three tasks.", 1, today - timedelta(days=2)),
    Habit(2, "Inbox zero", "Ben", "paused", ("work",), 4, "Clear email after lunch.", 1, today - timedelta(days=1)),
    Habit(3, "Evening walk", "Cara", "active", ("health", "outdoor"), 31, "Walk at least 20 minutes.", 1, today),
    Habit(4, "Read fiction", "Ava", "archived", ("learning",), 9, "A chapter before bed.", None, None),
    Habit(5, "Stretch break", "Drew", "active", ("health", "focus"), 22, "Five-minute stretch every afternoon.", 1, today - timedelta(days=1)),
    Habit(6, "Weekly review", "Ben", "paused", ("work", "planning"), 12, "Review goals every Friday.", 7, today - timedelta(days=10)),
    Habit(7, "Hydration check", "Cara", "active", ("health",), 27, "Drink water before coffee.", 1, today),
    Habit(8, "Budget update", "Drew", "archived", ("finance",), 6, "Reconcile personal spending.", None, None),
    Habit(9, "Code kata", "Ava", "active", ("learning", "work"), 15, "Practice one kata.", 2, today + timedelta(days=1)),
]


VALID_STATUSES = ("active", "paused", "archived")
VALID_DUE_STATUSES = ("overdue", "today", "upcoming", "none")


def list_tags() -> list[str]:
    tags = {tag for habit in HABITS for tag in habit.tags}
    return sorted(tags)


def filter_habits(q: str = "", status: str = "", tag: str = "", due_status: str = "") -> list[Habit]:
    habits = HABITS

    normalized_query = q.strip().lower()
    if normalized_query:
        habits = [
            habit
            for habit in habits
            if normalized_query in habit.name.lower()
            or normalized_query in habit.owner.lower()
            or normalized_query in habit.notes.lower()
        ]

    if status:
        habits = [habit for habit in habits if habit.status == status]

    if tag:
        habits = [habit for habit in habits if tag in habit.tags]

    if due_status:
        habits = [habit for habit in habits if habit.due_status == due_status]

    return sorted(habits, key=lambda habit: (-habit.streak, habit.name))
