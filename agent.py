"""The agent loop: ask the model, run the tool it picks, and repeat until it answers."""

import json
import time
from typing import Literal
from uuid import uuid4

from pydantic import BaseModel

from model import Answer, Message, Model
from tools import ToolError, call_tool, describe_tools

MAX_TURNS = 5


class Step(BaseModel):
    """One line of the trace."""

    kind: Literal["model", "tool"]
    name: str
    ok: bool
    detail: str
    duration_ms: float
    input_tokens: int = 0
    output_tokens: int = 0


class Run(BaseModel):
    id: str
    question: str
    status: Literal["completed", "turn_limit", "failed"]
    answer: Answer | None = None
    steps: list[Step] = []


def elapsed_ms(started: float) -> float:
    return round((time.perf_counter() - started) * 1000, 2)


async def run_agent(question: str, model: Model, max_turns: int = MAX_TURNS) -> Run:
    run = Run(id=str(uuid4()), question=question, status="turn_limit")
    messages = [Message(role="user", content=question)]
    for _ in range(max_turns):
        started = time.perf_counter()
        try:
            turn = await model.respond(messages, describe_tools())
        except Exception as error:
            # The trace keeps the kind of error only, because its text could hold private details.
            run.steps.append(
                Step(kind="model", name=model.name, ok=False, detail=type(error).__name__, duration_ms=elapsed_ms(started))
            )
            run.status = "failed"
            return run
        action = turn.action
        run.steps.append(
            Step(
                kind="model",
                name=model.name,
                ok=True,
                detail="answered" if isinstance(action, Answer) else f"asked for {action.name}",
                duration_ms=elapsed_ms(started),
                input_tokens=turn.input_tokens,
                output_tokens=turn.output_tokens,
            )
        )
        if isinstance(action, Answer):
            run.answer = action
            run.status = "completed"
            return run

        messages.append(Message(role="model", content=action.model_dump_json()))
        started = time.perf_counter()
        try:
            result, ok, detail = call_tool(action.name, action.arguments), True, "returned a result"
        except ToolError as error:
            # The model sees the problem, so it can correct itself on its next turn.
            result, ok, detail = json.dumps({"error": str(error)}), False, str(error)
        run.steps.append(
            Step(kind="tool", name=action.name, ok=ok, detail=detail, duration_ms=elapsed_ms(started))
        )
        messages.append(Message(role="tool", content=result))
    return run
