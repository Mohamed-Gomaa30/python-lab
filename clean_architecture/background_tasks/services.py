import logging
from pathlib import Path

from db import SessionLocal
from repository import SqlRepository
from schemas import Status

logger = logging.getLogger(__name__)


def process_document(path: Path) -> None:
    """The real work goes here (parsing, OCR, embeddings...)."""
    content = path.read_bytes()
    if not content:
        raise ValueError("The file is empty")
    logger.info("Processed %s (%d bytes)", path.name, len(content))


# Plain `def`: FastAPI runs it in a thread, so blocking work can't freeze the server.
def process_file(doc_id: str) -> None:
    # The task opens its own session instead of borrowing the request's.
    with SessionLocal() as session:
        repo = SqlRepository(session)

        document = repo.get(doc_id)
        if document is None:
            logger.error("Document %s not found", doc_id)
            return

        try:
            repo.update_status(doc_id, Status.processing)
            process_document(document.doc_path)
            repo.update_status(doc_id, Status.done)
        except Exception:
            # The client already has its response: the status is how it learns of a failure.
            logger.exception("Processing document %s failed", doc_id)
            session.rollback()
            repo.update_status(doc_id, Status.failed)
