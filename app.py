from typing import Annotated

from fastapi import Depends, FastAPI
from pydantic import BaseModel, Field

from agent import Run, run_agent
from catalogue import BOOKS, Book
from model import Model, OfflineModel

app = FastAPI(title="StartWarm library assistant")


class Question(BaseModel):
    question: str = Field(min_length=1, max_length=500)


def get_model() -> Model:
    """Tests replace this to choose what the model does."""
    return OfflineModel()


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/books", response_model=dict[str, list[Book]])
def books():
    return {"books": list(BOOKS)}


@app.post("/runs", response_model=Run)
async def create_run(body: Question, model: Annotated[Model, Depends(get_model)]):
    return await run_agent(body.question, model)
