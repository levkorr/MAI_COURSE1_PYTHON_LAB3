from dataclasses import dataclass
from datetime import date

from .errors import InvalidDateError, InvalidItemError


@dataclass(frozen=True)
class Date:
    day: int
    month: int
    year: int

    def __post_init__(self):
        for value in (self.day, self.month, self.year):
            if type(value) != int:
                raise InvalidDateError(self.day, self.month, self.year)

        try:
            date(self.year, self.month, self.day)
        except (ValueError, OverflowError):
            raise InvalidDateError(self.day, self.month, self.year)

    def __str__(self):
        return f"{self.day:02d}.{self.month:02d}.{self.year:04d}"


@dataclass(frozen=True)
class MediaItem:
    id: str
    name: str
    category: str
    release_date: Date
    file_format: str
    size: int

    def __post_init__(self):
        fields = (
            ("id", self.id),
            ("name", self.name),
            ("category", self.category),
            ("file_format", self.file_format),
        )
        for field, value in fields:
            if not isinstance(value, str) or not value.strip():
                raise InvalidItemError(field)

        if not isinstance(self.release_date, Date):
            raise InvalidItemError("release_date")

        if type(self.size) != int or self.size <= 0:
            raise InvalidItemError("size")
