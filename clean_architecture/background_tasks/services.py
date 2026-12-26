import logging
from pathlib import Path
from repository import Repository
from schemas import Status

logger = logging.getLogger(__name__)

def _process_document(path: Path) -> None:
    
    content = path.read_bytes()
    if not content:
        raise ValueError("The file is empty")
    logger.info("Processed %s (%d bytes)", path.name, len(content))

def process_file(doc_id: str, repo:Repository) -> None:

    document = repo.get(doc_id)
    if document is None:
        logger.error("Document %s not found", doc_id)
        return

    try:
        repo.update_status(doc_id, Status.processing)
        _process_document(document.doc_path)
        repo.update_status(doc_id, Status.done)
    except Exception:
        logger.exception("Processing document %s failed", doc_id)
        repo.rollback()
        repo.update_status(doc_id, Status.failed)
