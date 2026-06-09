from dataclasses import dataclass
from datetime import date, timedelta
from typing import Optional


@dataclass(frozen=True)
class Habit:
    id: int
    name: str
    owner: str
    status: str
    tags: tuple[str, ...]
    streak: int
    notes: str
    frequency_days: Optional[int] = None
    last_completed: Optional[date] = None

    @property
    def next_due(self) -> Optional[date]:
        if self.frequency_days is None or self.last_completed is None:
            return None
        return self.last_completed + timedelta(days=self.frequency_days)

    @property
    def due_status(self) -> str:
        nd = self.next_due
        if nd is None:
            return "none"
        today = date.today()
        if nd < today:
            return "overdue"
        if nd == today:
            return "today"
        return "upcoming"
