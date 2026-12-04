import json
from dataclasses import asdict, replace

import pytest

from medialib.catalog import Catalog
from medialib.constants import FORMAT_VERSION
from medialib.errors import CorruptedFileError, UnsupportedFormatError
from medialib.models import Date, MediaItem
from medialib.storage import load_catalog, save_catalog


def test_save_and_load(tmp_path):
    catalog = Catalog()
    film = MediaItem(
        id="2",
        name="Фильм",
        category="Video",
        release_date=Date(29, 2, 2024),
        file_format="mp4",
        size=100,
    )
    song = replace(film, id="1", name="Песня",
                   category="Audio", file_format="mp3")
    catalog.add(film)
    catalog.add(song)

    path = tmp_path / "catalog.json"
    save_catalog(catalog, path)

    assert list(load_catalog(path)) == [film, song]


def test_corrupted_json(tmp_path):
    path = tmp_path / "catalog.json"
    path.write_text('{"format_version":', encoding="utf-8")

    with pytest.raises(CorruptedFileError):
        load_catalog(path)


def test_unsupported_format_version(tmp_path):
    path = tmp_path / "catalog.json"
    path.write_text('{"format_version": 999, "items": []}', encoding="utf-8")

    with pytest.raises(UnsupportedFormatError, match="999"):
        load_catalog(path)


def test_load_keeps_catalog_when_second_item_is_invalid(tmp_path):
    catalog = Catalog()
    original = MediaItem(
        id="1",
        name="Original film",
        category="Video",
        release_date=Date(1, 1, 2024),
        file_format="mp4",
        size=100,
    )
    catalog.add(original)

    valid_item = replace(original, id="2", name="New film")
    invalid_item = asdict(replace(original, id="3"))
    invalid_item["size"] = 0

    path = tmp_path / "catalog.json"
    data = {
        "format_version": FORMAT_VERSION,
        "items": [asdict(valid_item), invalid_item],
    }
    path.write_text(json.dumps(data), encoding="utf-8")

    with pytest.raises(CorruptedFileError):
        catalog.load(path)

    assert list(catalog) == [original]
    assert catalog.get("1") is original
