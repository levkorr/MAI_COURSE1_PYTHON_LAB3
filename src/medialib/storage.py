import json
from dataclasses import asdict

from .catalog import Catalog
from .constants import FORMAT_VERSION
from .errors import CatalogError, CorruptedFileError, UnsupportedFormatError
from .models import Date, MediaItem


def save_catalog(catalog, path):
    data = {
        "format_version": FORMAT_VERSION,
        "items": [asdict(item) for item in catalog],
    }

    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)


def read_items(path):
    try:
        with open(path, "r", encoding="utf-8") as file:
            data = json.load(file)
    except (json.JSONDecodeError, UnicodeDecodeError):
        raise CorruptedFileError(path)

    if not isinstance(data, dict):
        raise CorruptedFileError(path)

    version = data.get("format_version")
    if type(version) != int:
        raise CorruptedFileError(path)

    if version != FORMAT_VERSION:
        raise UnsupportedFormatError(version)

    items = data.get("items")
    if not isinstance(items, list):
        raise CorruptedFileError(path)

    return items


def load_catalog(path):
    items = read_items(path)
    catalog = Catalog()

    for item in items:
        try:
            date_fields = item["release_date"]
            release_date = Date(
                day=date_fields["day"],
                month=date_fields["month"],
                year=date_fields["year"],
            )
            media_item = MediaItem(
                id=item["id"],
                name=item["name"],
                category=item["category"],
                release_date=release_date,
                file_format=item["file_format"],
                size=item["size"],
            )
            catalog.add(media_item)
        except (CatalogError, KeyError, TypeError):
            raise CorruptedFileError(path)

    return catalog
