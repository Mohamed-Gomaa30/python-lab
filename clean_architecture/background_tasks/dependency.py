from collections.abc import Iterator
from db import SessionLocal 
from repository import Repository, SqlRepository

def get_repository() -> Iterator[Repository]:

    session = SessionLocal()
    try:
        yield SqlRepository(session)
    finally:
        session.close()
