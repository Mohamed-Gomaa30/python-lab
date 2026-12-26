import logging
from pathlib import Path
from schemas import Status
from unit_of_work import UnitOfWork

logger = logging.getLogger(__name__)

# ----------- helpers -----------
def _process_document(path: Path) -> None:
    
    content = path.read_bytes()
    if not content:
        raise ValueError("The file is empty")
    logger.info("Processed %s (%d bytes)", path.name, len(content))

def process_file(doc_id: str, uow: UnitOfWork) -> None:

    with uow: 
        doc = uow.document.get(doc_id)
        if doc is None:
            logger.error("Document %s not found", doc_id)
            return

        uow.document.update_status(doc_id, Status.processing)
        uow.commit()

        try:
            _process_document(doc.doc_path)
            uow.document.update_status(doc_id, Status.done)
            uow.commit()
            
        except Exception:
            logger.exception("Processing document %s failed", doc_id)
            uow.rollback()
            uow.document.update_status(doc_id, Status.failed)
            uow.commit()