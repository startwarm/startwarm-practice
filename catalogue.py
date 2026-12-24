"""A made-up library catalogue. It is the only thing the assistant knows about."""

from pydantic import BaseModel


class Book(BaseModel):
    id: str
    title: str
    available: bool
    summary: str


BOOKS = (
    Book(
        id="book-1",
        title="Engineering Together",
        available=True,
        summary="How software teams share decisions, review each other's work and settle disagreements.",
    ),
    Book(
        id="book-2",
        title="Reliable Services",
        available=False,
        summary="Timeouts, retries, health checks and graceful shutdown for services people depend on.",
    ),
    Book(
        id="book-3",
        title="Reading the Logs",
        available=True,
        summary="Finding the cause of an outage with structured logs, metrics and traces.",
    ),
    Book(
        id="book-4",
        title="Small Database Changes",
        available=True,
        summary="Changing a busy database schema in safe steps, with a way back at every step.",
    ),
    Book(
        id="book-5",
        title="Exactly Once, Mostly",
        available=True,
        summary="Idempotency keys, duplicate messages and payments that survive a repeated request.",
    ),
    Book(
        id="book-6",
        title="Threat Models for Busy People",
        available=False,
        summary="Trust boundaries, least privilege and spotting risky designs before they ship.",
    ),
)
