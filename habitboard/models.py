from dataclasses import dataclass


@dataclass(frozen=True)
class Habit:
    id: int
    name: str
    owner: str
    status: str
    tags: tuple[str, ...]
    streak: int
    notes: str
