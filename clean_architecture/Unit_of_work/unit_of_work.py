from abc import ABC, abstractmethod 
from repository import Repository, SqlRepository
from db import SessionLocal 


class UnitOfWork(ABC): 

    document : Repository
    
    def __enter__(self):
        return self

    def __exit__(self, *args):
        self.rollback()

    @abstractmethod 
    def commit(self) -> None: ...  
    
    @abstractmethod 
    def rollback(self) -> None: ...  


class SqlUnitOfWork(UnitOfWork): 

    def __init__(self, session_factory=SessionLocal):
        self._session_factory = session_factory

    def __enter__(self):
        self._session = self._session_factory()
        self.document = SqlRepository(self._session)
        return super().__enter__()
        
    def __exit__(self, *args):
        super().__exit__(*args)
        self._session.close()

    def commit(self):
        self._session.commit()

    def rollback(self):
        self._session.rollback()