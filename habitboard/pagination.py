from dataclasses import dataclass
from math import ceil


@dataclass(frozen=True)
class Page:
    items: list
    page: int
    per_page: int
    total: int

    @property
    def pages(self) -> int:
        return max(ceil(self.total / self.per_page), 1)

    @property
    def has_prev(self) -> bool:
        return self.page > 1

    @property
    def has_next(self) -> bool:
        return self.page < self.pages

    @property
    def prev_num(self) -> int:
        return max(self.page - 1, 1)

    @property
    def next_num(self) -> int:
        return min(self.page + 1, self.pages)


def paginate(items: list, page: int, per_page: int) -> Page:
    page = max(page, 1)
    total = len(items)
    start = (page - 1) * per_page
    end = start + per_page
    return Page(items[start:end], page, per_page, total)
