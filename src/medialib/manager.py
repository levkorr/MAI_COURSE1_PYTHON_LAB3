from .catalog import Catalog
from .errors import CatalogError, InvalidItemError
from .models import Date, MediaItem
from .storage import load_catalog, save_catalog


def parse_help():
    print("""
Medialib - interactive media catalog

Usage:
    python -m medialib [CATALOG]
    python -m medialib --help

Start without CATALOG to open an empty catalog in memory.
Use load CATALOG to open another catalog during the session.

Commands:
    help                     Show this help.
    list                     Show all items.
    get ID                   Show an item by ID.
    find-name QUERY          Find items by part of the name, ignoring case.
    find-category CATEGORY   Find items by exact category.
    count                    Show the number of items.
    contains ID              Check whether an ID exists.
    add                      Enter item fields and add the item.
    remove ID                Remove an item by ID.
    load CATALOG             Open another catalog in this session.
    save [CATALOG]           Save to the current file or choose a file.
    exit                     End the session.

Changes are saved automatically when a file is selected.
""".strip())


def read_media_item():
    item_id = input("ID: ").strip()
    name = input("Name: ").strip()
    category = input("Category: ").strip()

    date_text = input("Release date (DD.MM.YYYY): ").strip()
    try:
        day, month, year = map(int, date_text.split("."))
    except ValueError:
        raise InvalidItemError("release_date")

    release_date = Date(day, month, year)
    file_format = input("File format: ").strip()

    try:
        size = int(input("File size in bytes: "))
    except ValueError:
        raise InvalidItemError("size")

    return MediaItem(item_id, name, category, release_date, file_format, size)


def add_media_item(path):
    try:
        catalog = load_catalog(path)
    except FileNotFoundError:
        catalog = Catalog()

    item = read_media_item()
    catalog.add(item)
    save_catalog(catalog, path)


def list_media_items(path):
    catalog = load_catalog(path)
    print_catalog(catalog)


def print_catalog(catalog):
    row_format = "{:<12} | {:<20.20} | {:<18} | {:<12} | {:<10} | {}"

    print(row_format.format("ID", "Name", "Category",
          "Release date", "Format", "Size"))
    for item in catalog:
        print(row_format.format(
            item.id,
            item.name,
            item.category,
            str(item.release_date),
            item.file_format,
            f"{item.size} bytes",
        ))


def run_session(path):
    if path is None:
        catalog = Catalog()
    else:
        catalog = load_catalog(path)

    while True:
        try:
            command, _, argument = input("medialib> ").strip().partition(" ")
        except EOFError:
            break

        command = command.lower()
        argument = argument.strip()

        if command == "exit":
            break

        if command == "list":
            print_catalog(catalog)
        elif command == "help":
            parse_help()
        elif command == "get":
            if not argument:
                raise CatalogError("Usage: get ID")

            item = catalog.get(argument)
            print_catalog([item])
        elif command == "find-name":
            if not argument:
                raise CatalogError("Usage: find-name QUERY")

            print_catalog(catalog.find_by_name(argument))
        elif command == "find-category":
            if not argument:
                raise CatalogError("Usage: find-category CATEGORY")

            print_catalog(catalog.find_by_category(argument))
        elif command == "count":
            print(f"Items: {len(catalog)}")
        elif command == "contains":
            if not argument:
                raise CatalogError("Usage: contains ID")

            print(argument in catalog)
        elif command == "add":
            item = read_media_item()
            catalog.add(item)

            if path is not None:
                try:
                    save_catalog(catalog, path)
                except OSError:
                    catalog.remove(item.id)
                    raise
        elif command == "remove":
            if not argument:
                raise CatalogError("Usage: remove ID")

            catalog.remove(argument)
            if path is not None:
                save_catalog(catalog, path)
        elif command == "load":
            if not argument:
                raise CatalogError("Usage: load CATALOG")

            catalog.load(argument)
            path = argument
        elif command == "save":
            save_path = argument or path
            if save_path is None:
                raise CatalogError("Usage: save CATALOG")

            save_catalog(catalog, save_path)
            path = save_path
        elif command:
            print(f"Unknown command: {command}")
