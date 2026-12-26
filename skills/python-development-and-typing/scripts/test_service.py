import asyncio
import subprocess
import sys
from pathlib import Path

import pytest

from service import MAX_BATCH, Result, collect, parse_keys


def test_parse_keys_validates_external_data() -> None:
    assert parse_keys({"keys": ["a", "b"]}) == ("a", "b")
    for payload in (
        {},
        {"keys": "a"},
        {"keys": [1]},
        {"keys": [""]},
        {"keys": ["a"] * (MAX_BATCH + 1)},
    ):
        with pytest.raises(ValueError):
            parse_keys(payload)


def test_order_and_concurrency_bound() -> None:
    async def scenario() -> None:
        active = 0
        peak = 0
        two_started = asyncio.Event()
        release_first = asyncio.Event()

        async def fetch(key: str) -> int:
            nonlocal active, peak
            active += 1
            peak = max(peak, active)
            if active == 2:
                two_started.set()
            try:
                if key == "a":
                    await two_started.wait()
                    await release_first.wait()
                elif key == "bb":
                    await two_started.wait()
                    release_first.set()
                return len(key)
            finally:
                active -= 1

        results = await collect(("a", "bb", "ccc"), fetch, limit=2, time_budget=5)
        assert results == [Result("a", 1), Result("bb", 2), Result("ccc", 3)]
        assert peak == 2
        assert active == 0

    asyncio.run(scenario())


def test_invalid_limit_and_timeout() -> None:
    async def fetch(key: str) -> int:
        pytest.fail(f"unexpected call: {key}")

    for limit in (0, -1):
        with pytest.raises(ValueError):
            asyncio.run(collect(("a",), fetch, limit=limit))
    for timeout in (0.0, float("nan"), float("inf")):
        with pytest.raises(ValueError):
            asyncio.run(collect(("a",), fetch, time_budget=timeout))
    with pytest.raises(ValueError):
        asyncio.run(collect(("a",) * (MAX_BATCH + 1), fetch))


def test_failure_cancels_sibling_and_cleans_up() -> None:
    async def scenario() -> None:
        started = asyncio.Event()
        closed = asyncio.Event()

        async def fetch(key: str) -> int:
            if key == "fail":
                await started.wait()
                raise RuntimeError("dependency failed")
            started.set()
            try:
                await asyncio.Event().wait()
                return 0
            finally:
                closed.set()

        with pytest.raises(ExceptionGroup) as error:
            await collect(("wait", "fail"), fetch, time_budget=5)
        assert any(isinstance(exc, RuntimeError) for exc in error.value.exceptions)
        assert closed.is_set()

    asyncio.run(scenario())


def test_deadline_cleans_up() -> None:
    async def scenario() -> None:
        started = asyncio.Event()
        closed = asyncio.Event()

        async def fetch(key: str) -> int:
            started.set()
            try:
                await asyncio.Event().wait()
                return len(key)
            finally:
                closed.set()

        with pytest.raises(TimeoutError):
            await collect(("a",), fetch, time_budget=0.05)
        assert started.is_set()
        assert closed.is_set()

    asyncio.run(scenario())


def test_caller_cancellation_propagates() -> None:
    async def scenario() -> None:
        started = asyncio.Event()
        closed = asyncio.Event()

        async def fetch(key: str) -> int:
            started.set()
            try:
                await asyncio.Event().wait()
                return len(key)
            finally:
                closed.set()

        async with asyncio.timeout(5):
            task = asyncio.create_task(collect(("a",), fetch))
            await started.wait()
            task.cancel()
            with pytest.raises(asyncio.CancelledError):
                await task
        assert closed.is_set()
        assert task.cancelled()

    asyncio.run(scenario())


def test_empty_batch() -> None:
    async def fetch(key: str) -> int:
        pytest.fail(f"unexpected call: {key}")

    assert asyncio.run(collect((), fetch)) == []


def test_type_checker_rejects_wrong_dependency(tmp_path: Path) -> None:
    bad = tmp_path / "bad_consumer.py"
    bad.write_text(
        "from service import collect\n"
        "async def wrong(key: str) -> str:\n"
        "    return key\n"
        "async def main() -> None:\n"
        "    await collect(('a',), wrong)\n",
        encoding="utf-8",
    )
    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "mypy",
            "--strict",
            "--no-incremental",
            "--cache-dir",
            str(tmp_path / "mypy-cache"),
            "service.py",
            str(bad),
        ],
        capture_output=True,
        text=True,
        check=False,
        timeout=30,
    )
    assert result.returncode == 1, result.stdout + result.stderr
    assert "bad_consumer.py:5" in result.stdout
    assert "[arg-type]" in result.stdout
