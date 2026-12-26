from collections.abc import Iterator
from db import SessionLocal
from repository import Repository, SqlRepository

def get_repository() -> Iterator[Repository]:

    session = SessionLocal() # create session 
    try:
        yield SqlRepository(session) # return session 
    finally:
        session.close() # close session
