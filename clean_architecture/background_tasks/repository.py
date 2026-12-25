from abc import ABC, abstractmethod
from sqlalchemy.orm import Session
from db import DocRow
from schemas import Document, Status

class Repository(ABC):
    @abstractmethod
    def add(self, document: Document) -> None: ...

    @abstractmethod
    def get(self, doc_id: str) -> Document | None: ... 

    @abstractmethod
    def update_status(self, doc_id: str, status: Status) -> None: ...

    @abstractmethod 
    def rollback() -> None: ... 

class SqlRepository(Repository):
    def __init__(self, session: Session) -> None:
        self._session = session

    def add(self, document: Document) -> None:
        self._session.add(
            DocRow(
                doc_id=document.doc_id,
                doc_path=str(document.doc_path),
                doc_status=document.doc_status.value
            )
        )
        self._session.commit()

    def get(self, doc_id: str) -> Document | None:
        row = self._session.get(DocRow, doc_id)
        if row is None:
            return None
        return Document(
            doc_id=row.doc_id, doc_path=row.doc_path, 
            doc_status=row.doc_status
        )

    def update_status(self, doc_id: str, status: Status) -> None:
        row = self._session.get(DocRow, doc_id)
        if row is None:
            raise LookupError(f"Document {doc_id} not found")
        row.doc_status = status.value
        self._session.commit()

    def rollback(self):
        self._session.rollback()

