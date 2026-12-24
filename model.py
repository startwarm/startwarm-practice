"""The model interface, with two stand-ins that need no API key and cost nothing."""

import json
from collections.abc import Iterable
from typing import Any, Literal, Protocol

from pydantic import BaseModel


class Message(BaseModel):
    role: Literal["user", "model", "tool"]
    content: str


class ToolCall(BaseModel):
    name: str
    arguments: dict[str, Any]


class Answer(BaseModel):
    text: str
    book_ids: list[str] = []


class Turn(BaseModel):
    """One reply from a model: use a tool, or give the final answer."""

    action: ToolCall | Answer
    input_tokens: int = 0
    output_tokens: int = 0


class Model(Protocol):
    name: str

    async def respond(self, messages: list[Message], tools: list[dict[str, Any]]) -> Turn: ...


class ScriptedModel:
    """Plays back a fixed list of turns. Put an exception in the list to act out a failure."""

    name = "scripted"

    def __init__(self, script: Iterable[Turn | Exception]) -> None:
        self._script = iter(script)
        self.calls = 0

    async def respond(self, messages: list[Message], tools: list[dict[str, Any]]) -> Turn:
        self.calls += 1
        step = next(self._script, None)
        if step is None:
            raise AssertionError("The script has no turns left.")
        if isinstance(step, Exception):
            raise step
        return step


class OfflineModel:
    """Searches with the question's own words, then repeats the best match. There is no AI in it."""

    name = "offline"

    async def respond(self, messages: list[Message], tools: list[dict[str, Any]]) -> Turn:
        action: ToolCall | Answer
        if messages[-1].role == "user":
            action = ToolCall(name="search_books", arguments={"query": messages[-1].content})
        else:
            found = json.loads(messages[-1].content)
            if isinstance(found, list) and found:
                action = Answer(text=f"{found[0]['title']}: {found[0]['summary']}", book_ids=[found[0]["id"]])
            else:
                action = Answer(text="I couldn't find a book about that.")
        return Turn(
            action=action,
            # A rough count, so the trace has numbers to work with.
            input_tokens=sum(len(message.content.split()) for message in messages),
            output_tokens=len(action.model_dump_json().split()),
        )
