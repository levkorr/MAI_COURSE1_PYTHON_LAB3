from dataclasses import replace

import pytest

from medialib.catalog import Catalog
from medialib.errors import DuplicateIdError, MissingItemError
from medialib.models import Date, MediaItem


def test_add_get_remove():
    catalog = Catalog()
    item = MediaItem(
        id="1",
        name="Film",
        category="Video",
        release_date=Date(1, 1, 2024),
        file_format="mp4",
        size=100,
    )

    assert catalog.add(item) is None
    assert catalog.get("1") is item
    assert catalog.remove("1") is item

    with pytest.raises(MissingItemError):
        catalog.get("1")

    with pytest.raises(MissingItemError):
        catalog.remove("1")


def test_duplicate_id():
    catalog = Catalog()
    item = MediaItem(
        id="1",
        name="Film",
        category="Video",
        release_date=Date(1, 1, 2024),
        file_format="mp4",
        size=100,
    )
    duplicate = replace(item, name="Another film")
    catalog.add(item)

    with pytest.raises(DuplicateIdError):
        catalog.add(duplicate)

    assert len(catalog) == 1
    assert catalog.get("1") is item


def test_search_and_iteration():
    catalog = Catalog()
    film = MediaItem(
        id="2",
        name="First Film",
        category="Video",
        release_date=Date(1, 1, 2024),
        file_format="mp4",
        size=100,
    )
    song = replace(film, id="1", name="A Song",
                   category="Audio", file_format="mp3")
    catalog.add(film)
    catalog.add(song)

    assert len(catalog) == 2
    assert "2" in catalog
    assert "3" not in catalog
    assert list(catalog) == [film, song]
    assert list(catalog) == [film, song]

    assert catalog.find_by_category("Video") == [film]
    found = catalog.find_by_name("fILm")
    assert found == [film]
    found.clear()
    assert catalog.find_by_name("fILm") == [film]
