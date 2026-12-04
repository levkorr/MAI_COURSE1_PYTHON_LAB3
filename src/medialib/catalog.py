from .errors import DuplicateIdError, InvalidItemError, MissingItemError
from .models import MediaItem


class Catalog:
    def __init__(self):
        self._items = {}

    def add(self, item):
        if not isinstance(item, MediaItem):
            raise InvalidItemError("item")

        if item.id in self._items:
            raise DuplicateIdError(item.id)

        self._items[item.id] = item

    def get(self, item_id):
        if item_id not in self._items:
            raise MissingItemError(item_id)

        return self._items[item_id]

    def remove(self, item_id):
        if item_id not in self._items:
            raise MissingItemError(item_id)

        return self._items.pop(item_id)

    def find_by_category(self, category):
        result = []
        for item in self._items.values():
            if item.category == category:
                result.append(item)

        return result

    def find_by_name(self, query):
        result = []
        query = query.casefold()
        for item in self._items.values():
            if query in item.name.casefold():
                result.append(item)

        return result

    def __len__(self):
        return len(self._items)

    def __iter__(self):
        """Перебирает объекты в порядке добавления."""
        return iter(self._items.values())

    def __contains__(self, item_id):
        return item_id in self._items

    def load(self, path):
        from .storage import load_catalog

        loaded_catalog = load_catalog(path)
        self._items = loaded_catalog._items
