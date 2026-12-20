from fastapi import Depends, FastAPI, HTTPException

from dependency import get_repository
from repository import Item, Repository

app = FastAPI(title="repo_pattern_and_DI")


@app.post("/items", status_code=201)
async def create_item(item: Item, repo: Repository = Depends(get_repository)) -> Item:
    repo.add(item)
    return item


@app.get("/items/{item_id}")
async def read_item(item_id: int, repo: Repository = Depends(get_repository)) -> Item:
    item = repo.get(item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return item
