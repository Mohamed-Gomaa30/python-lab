from pathlib import Path
from uuid import uuid4
from schemas import Document, Status
from fastapi import FastAPI, BackgroundTasks, UploadFile, Depends, HTTPException
from dependency import get_uow
from services import process_file
from unit_of_work import UnitOfWork, SqlUnitOfWork

app = FastAPI(title="Unit-of-Work")

upload_dir = Path(__file__).resolve().parent / "upload"
upload_dir.mkdir(exist_ok=True)

@app.post("/upload")
async def upload_doc(file: UploadFile, background: BackgroundTasks,
                    uow: UnitOfWork = Depends(get_uow)):

    doc_id = str(uuid4())
    file_path = upload_dir / f"{doc_id}_{Path(file.filename).name}" 
    file_path.write_bytes(await file.read())

    doc_row = Document(doc_id=doc_id, doc_path=file_path, doc_status=Status.pending)

    with uow:    
        uow.document.add(doc_row)
        uow.commit()

    # There is the problem, API here who is initiate the session. So here the UoW come to solve this problem.
    # iniate the session and create repo will be done into a one place. 
    background.add_task(process_file, doc_row.doc_id, SqlUnitOfWork())

    return doc_row

@app.get("/upload/{file_id}")
def get_file_status(file_id: str, uow: UnitOfWork = Depends(get_uow)): 
    with uow: 
        doc = uow.document.get(file_id)
        
    if doc is None: 
        raise HTTPException(status_code=404, detail="Document not found") 

    return doc


 
