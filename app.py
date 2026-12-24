from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="StartWarm synthetic catalogue")

class Book(BaseModel):
    id: str
    title: str
    available: bool

BOOKS = (
    Book(id="book-1", title="Engineering Together", available=True),
    Book(id="book-2", title="Reliable Services", available=False),
)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/books", response_model=dict[str, list[Book]])
def books():
    return {"books": list(BOOKS)}
