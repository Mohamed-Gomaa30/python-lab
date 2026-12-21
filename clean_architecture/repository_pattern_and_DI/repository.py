from abc import ABC, abstractmethod
from pydantic import BaseModel
from sqlalchemy.orm import Session 
from db import ItemRow 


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
        self._items: dict[int, str] = {}

    def add(self, item: Item) -> None:
        self._items[item.key] = item.item

    def get(self, key: int) -> Item | None:
        value = self._items.get(key)
        return Item(key = key, item = value) if value is not None else None 

class SqlRepository(Repository): 

    def __init__(self, session: Session):
        self._session = session

    def add(self, item: Item): 
        self._session.add(ItemRow(key=item.key, item=item.item))
        self._session.commit()

    def get(self, key): 
        row_res = self._session.get(ItemRow, key)
        return Item(key = row_res.key, item = row_res.item) if row_res is not None else None 

        
