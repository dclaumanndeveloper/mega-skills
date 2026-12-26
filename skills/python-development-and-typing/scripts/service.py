"""Typed finite-batch service with structured, cooperative cancellation."""

import asyncio
import math
from collections.abc import Awaitable, Callable, Mapping, Sequence
from dataclasses import dataclass

MAX_BATCH = 100


@dataclass(frozen=True, slots=True)
class Result:
    key: str
    value: int


def parse_keys(payload: Mapping[str, object]) -> tuple[str, ...]:
    raw = payload.get("keys")
    if not isinstance(raw, list) or len(raw) > MAX_BATCH:
        raise ValueError("keys must be a bounded list")
    items: Sequence[object] = raw
    keys: list[str] = []
    for value in items:
        if not isinstance(value, str) or not value:
            raise ValueError("each key must be a nonempty string")
        keys.append(value)
    return tuple(keys)


async def collect(
    keys: Sequence[str],
    fetch: Callable[[str], Awaitable[int]],
    *,
    limit: int = 4,
    time_budget: float = 10.0,
) -> list[Result]:
    """Return results in input order or raise; never return partial results.

    The deadline includes waiting for a slot. TaskGroup cancels and joins siblings
    upon ordinary task failure; the caller owns any external side effects.
    The fetch dependency must cooperate with cancellation and clean up resources.
    """
    if limit < 1 or len(keys) > MAX_BATCH:
        raise ValueError("invalid concurrency limit or batch size")
    if not math.isfinite(time_budget) or time_budget <= 0:
        raise ValueError("timeout must be positive and finite")
    slots = asyncio.Semaphore(limit)

    async def run(key: str) -> Result:
        async with slots:
            return Result(key, await fetch(key))

    async with asyncio.timeout(time_budget), asyncio.TaskGroup() as group:
        tasks = [group.create_task(run(key)) for key in keys]
    return [task.result() for task in tasks]
