from functools import lru_cache

from repository import InMemoryRepository, Repository


@lru_cache  
def get_repository() -> Repository:

    return InMemoryRepository()
