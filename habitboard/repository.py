from .models import Habit


HABITS = [
    Habit(1, "Morning planning", "Ava", "active", ("work", "focus"), 18, "Plan the top three tasks."),
    Habit(2, "Inbox zero", "Ben", "paused", ("work",), 4, "Clear email after lunch."),
    Habit(3, "Evening walk", "Cara", "active", ("health", "outdoor"), 31, "Walk at least 20 minutes."),
    Habit(4, "Read fiction", "Ava", "archived", ("learning",), 9, "A chapter before bed."),
    Habit(5, "Stretch break", "Drew", "active", ("health", "focus"), 22, "Five-minute stretch every afternoon."),
    Habit(6, "Weekly review", "Ben", "paused", ("work", "planning"), 12, "Review goals every Friday."),
    Habit(7, "Hydration check", "Cara", "active", ("health",), 27, "Drink water before coffee."),
    Habit(8, "Budget update", "Drew", "archived", ("finance",), 6, "Reconcile personal spending."),
    Habit(9, "Code kata", "Ava", "active", ("learning", "work"), 15, "Practice one kata."),
]


VALID_STATUSES = ("active", "paused", "archived")


def list_tags() -> list[str]:
    tags = {tag for habit in HABITS for tag in habit.tags}
    return sorted(tags)


def filter_habits(q: str = "", status: str = "", tag: str = "") -> list[Habit]:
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

    return sorted(habits, key=lambda habit: (-habit.streak, habit.name))
