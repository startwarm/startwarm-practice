"""Asks every question in eval_cases.json and checks which books the answer relies on."""

import argparse
import asyncio
import json
from collections.abc import Sequence
from pathlib import Path

from pydantic import BaseModel

from agent import run_agent
from model import Model, OfflineModel

CASES = Path(__file__).with_name("eval_cases.json")


class Case(BaseModel):
    id: str
    question: str
    # Leave this empty when the catalogue has no answer.
    expected_book_ids: list[str]


class Result(BaseModel):
    case: Case
    passed: bool
    book_ids: list[str]


def load_cases(path: Path = CASES) -> list[Case]:
    return [Case.model_validate(item) for item in json.loads(path.read_text(encoding="utf-8"))]


async def evaluate(model: Model, cases: Sequence[Case]) -> list[Result]:
    results = []
    for case in cases:
        run = await run_agent(case.question, model)
        book_ids = run.answer.book_ids if run.answer else []
        passed = run.status == "completed" and set(book_ids) == set(case.expected_book_ids)
        results.append(Result(case=case, passed=passed, book_ids=book_ids))
    return results


def main(arguments: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--threshold", type=float, default=0.75, help="lowest pass rate to accept, from 0 to 1")
    threshold = parser.parse_args(arguments).threshold
    results = asyncio.run(evaluate(OfflineModel(), load_cases()))
    for result in results:
        print(f"{'pass' if result.passed else 'FAIL'}  {result.case.id}: {', '.join(result.book_ids) or 'no book'}")
    passed = sum(result.passed for result in results)
    print(f"{passed} of {len(results)} passed")
    return 0 if results and passed / len(results) >= threshold else 1


if __name__ == "__main__":
    raise SystemExit(main())
