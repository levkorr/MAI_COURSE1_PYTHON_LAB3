import pytest

from medialib.errors import InvalidDateError, InvalidItemError
from medialib.models import Date, MediaItem


def test_valid_media_item():
    item = MediaItem(
        id="1",
        name="Film",
        category="Video",
        release_date=Date(29, 2, 2024),
        file_format="mp4",
        size=100,
    )

    assert item.release_date == Date(29, 2, 2024)
    assert item.size == 100


@pytest.mark.parametrize("size", [0, -1, True, "100"])
def test_invalid_size(size):
    with pytest.raises(InvalidItemError, match="size"):
        MediaItem(
            id="1",
            name="Film",
            category="Video",
            release_date=Date(1, 1, 2024),
            file_format="mp4",
            size=size,
        )


def test_empty_name():
    with pytest.raises(InvalidItemError, match="name"):
        MediaItem(
            id="1",
            name=" ",
            category="Video",
            release_date=Date(1, 1, 2024),
            file_format="mp4",
            size=100,
        )


def test_invalid_date():
    with pytest.raises(InvalidDateError):
        Date(29, 2, 2023)
