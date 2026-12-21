from enum import Enum
from pathlib import Path
from pydantic import BaseModel

class Status(str, Enum):
    pending = "pending"
    processing = "processing"
    done = "done"
    failed = "failed"


class Document(BaseModel):
    doc_id: str
    doc_path: Path
    doc_status: Status
