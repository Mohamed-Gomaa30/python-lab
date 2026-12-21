from pathlib import Path
from uuid import uuid4
from schemas import Document, Status
from fastapi import FastAPI, BackgroundTasks, UploadFile, Depends
from dependency import get_repository
from repository import Repository
from services import process_file

app = FastAPI(title="Background-Task")

upload_dir = Path(__file__).resolve().parent / "upload"
upload_dir.mkdir(exist_ok=True)

@app.post("/upload")
async def upload_doc(file: UploadFile, background: BackgroundTasks,
                    repo: Repository = Depends(get_repository)):

    doc_id = str(uuid4())
    file_path = upload_dir / f"{doc_id}_{Path(file.filename).name}" 
    file_path.write_bytes(await file.read())

    doc_row = Document(doc_id=doc_id, doc_path=file_path, doc_status=Status.pending)
    repo.add(doc_row)

    background.add_task(process_file, doc_row.doc_id)

    return doc_row


@app.get("/upload/{file_id}")
def get_file_status(file_id: str, repo: Repository = Depends(get_repository)): 
    status = repo.get(file_id) 
    return status


