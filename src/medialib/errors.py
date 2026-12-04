class CatalogError(Exception):
    "Родительский класс всех ошибок каталога"
    pass


class InvalidItemError(CatalogError):
    "Неверный объект медиатеки"

    def __init__(self, field):
        super().__init__(f"Invalid media item field: {field}")


class DuplicateIdError(CatalogError):
    "В каталоге уже есть объект с таким ID"

    def __init__(self, item_id):
        super().__init__(f"Duplicate item ID: {item_id}")


class MissingItemError(CatalogError):
    "В каталоге нет объекта с таким ID"

    def __init__(self, item_id):
        super().__init__(f"Item not found: {item_id}")


class UnsupportedFormatError(CatalogError):
    "Неподдерживаемая версия формата"

    def __init__(self, format):
        super().__init__(f"Unsupported format version: {format}")


class CorruptedFileError(CatalogError):
    "Повреждённый файл каталога"

    def __init__(self, path):
        super().__init__(f"Corrupted catalog file: {path}")


class InvalidDateError(CatalogError):
    "Неверная дата"

    def __init__(self, day, month, year):
        super().__init__(f"Invalid file date: {day}.{month}.{year}")
