"""The tools the assistant may use. A model only asks for a tool; this code decides what happens."""

import json
import re
from collections.abc import Callable
from dataclasses import dataclass
from typing import Any

from pydantic import BaseModel, ConfigDict, Field, ValidationError

from catalogue import BOOKS, Book

COMMON_WORDS = frozenset(
    "a about an and any are book books by can do for have how i in is it me of on or the to we what which with you your".split()
)


class ToolError(Exception):
    """A problem the model can read and recover from."""


class SearchBooks(BaseModel):
    model_config = ConfigDict(extra="forbid")
    query: str = Field(min_length=1, max_length=500, description="Words to look for")


class GetBook(BaseModel):
    model_config = ConfigDict(extra="forbid")
    book_id: str = Field(min_length=1, max_length=50, description="For example book-1")


def words(text: str) -> set[str]:
    return set(re.findall(r"[a-z0-9]+", text.lower())) - COMMON_WORDS


def search_books(arguments: SearchBooks) -> list[Book]:
    """Returns up to three books that share words with the query, best match first."""
    wanted = words(arguments.query)
    scored = [(len(wanted & words(f"{book.title} {book.summary}")), book) for book in BOOKS]
    matches = sorted((item for item in scored if item[0]), key=lambda item: -item[0])
    return [book for _, book in matches[:3]]


def get_book(arguments: GetBook) -> list[Book]:
    for book in BOOKS:
        if book.id == arguments.book_id:
            return [book]
    raise ToolError(f"There is no book with the id {arguments.book_id!r}.")


@dataclass(frozen=True)
class Tool:
    name: str
    description: str
    arguments: type[BaseModel]
    run: Callable[[Any], list[Book]]


TOOLS = {
    tool.name: tool
    for tool in (
        Tool("search_books", "Find books by words in the title or summary.", SearchBooks, search_books),
        Tool("get_book", "Get one book by its id.", GetBook, get_book),
    )
}


def describe_tools() -> list[dict[str, Any]]:
    """What a model is told about each tool."""
    return [
        {
            "name": tool.name,
            "description": tool.description,
            "input_schema": tool.arguments.model_json_schema(),
        }
        for tool in TOOLS.values()
    ]


def call_tool(name: str, arguments: dict[str, Any]) -> str:
    """Checks the arguments, runs the tool and returns its result as JSON."""
    tool = TOOLS.get(name)
    if tool is None:
        raise ToolError(f"There is no tool called {name!r}.")
    try:
        checked = tool.arguments.model_validate(arguments)
    except ValidationError as error:
        problems = [f"{'.'.join(map(str, item['loc']))}: {item['msg']}" for item in error.errors()]
        raise ToolError("Invalid arguments. " + "; ".join(problems)) from error
    return json.dumps([book.model_dump() for book in tool.run(checked)])
