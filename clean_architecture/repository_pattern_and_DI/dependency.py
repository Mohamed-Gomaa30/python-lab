from collections.abc import Iterator

from db import SessionLocal
from repository import Repository, SqlRepository


def get_repository() -> Iterator[Repository]:
    # A new session per request, closed when the request ends.
    session = SessionLocal()
    try:
        yield SqlRepository(session)
    finally:
        session.close()
