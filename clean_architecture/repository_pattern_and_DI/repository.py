from abc import ABC, abstractmethod
from pydantic import BaseModel


class Item(BaseModel):
    key: int
    item: str


class Repository(ABC):
    """The contract: routes depend on this, never on a concrete class."""

    @abstractmethod
    def add(self, item: Item) -> None: ...

    @abstractmethod
    def get(self, key: int) -> Item | None: ...


class InMemoryRepository(Repository):
    def __init__(self) -> None:
        self._items: dict[int, Item] = {}

    def add(self, item: Item) -> None:
        self._items[item.key] = item

    def get(self, key: int) -> Item | None:
        return self._items.get(key)
