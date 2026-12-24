import asyncio

import evaluate
from agent import run_agent
from model import Answer, OfflineModel, ScriptedModel, ToolCall, Turn


def use(name, **arguments):
    return Turn(action=ToolCall(name=name, arguments=arguments), input_tokens=10, output_tokens=5)


def answer(text, *book_ids):
    return Turn(action=Answer(text=text, book_ids=list(book_ids)), input_tokens=20, output_tokens=8)


def run(*script, **options):
    return asyncio.run(run_agent("Is Reliable Services available?", ScriptedModel(script), **options))


def test_uses_a_tool_then_answers():
    result = run(use("get_book", book_id="book-2"), answer("Not right now.", "book-2"))
    assert result.status == "completed"
    assert result.answer == Answer(text="Not right now.", book_ids=["book-2"])
    assert [(step.kind, step.name, step.ok) for step in result.steps] == [
        ("model", "scripted", True),
        ("tool", "get_book", True),
        ("model", "scripted", True),
    ]
    assert sum(step.input_tokens for step in result.steps) == 30


def test_model_can_recover_from_a_bad_tool_call():
    result = run(
        use("delete_book", book_id="book-2"),
        use("get_book", id="book-2"),
        use("get_book", book_id="book-99"),
        answer("I couldn't find it."),
    )
    assert result.status == "completed"
    problems = [step.detail for step in result.steps if not step.ok]
    assert len(problems) == 3
    assert "no tool called 'delete_book'" in problems[0]
    assert "book_id: Field required" in problems[1]
    assert "no book with the id 'book-99'" in problems[2]


def test_stops_at_the_turn_limit():
    result = run(*[use("search_books", query="services")] * 3, max_turns=3)
    assert result.status == "turn_limit"
    assert result.answer is None
    assert len(result.steps) == 6


def test_model_failure_ends_the_run_without_its_message():
    result = run(TimeoutError("private provider detail"))
    assert result.status == "failed"
    assert result.steps[0].detail == "TimeoutError"
    assert "private" not in result.model_dump_json()


def test_evaluation_shows_what_word_search_misses():
    results = asyncio.run(evaluate.evaluate(OfflineModel(), evaluate.load_cases()))
    assert [result.case.id for result in results if not result.passed] == ["different-words"]


def test_evaluation_fails_below_the_threshold(capsys):
    assert evaluate.main([]) == 0
    assert evaluate.main(["--threshold", "0.95"]) == 1
    assert "6 of 7 passed" in capsys.readouterr().out
