"""Single-writer package manager for the integer-expression compiler."""
import argparse
from graphlib import TopologicalSorter
import hashlib
import json
import os
from pathlib import Path
import re
import sys
from tempfile import NamedTemporaryFile
from urllib.parse import urlsplit
from urllib.request import build_opener, HTTPRedirectHandler, Request

ROOT = Path(__file__).resolve().parents[2] / "incremental-compilation-and-cache" / "scripts"
if not (ROOT / "incremental.py").is_file():
    sys.exit("Install incremental-compilation-and-cache and its compiler dependency.")
sys.path.insert(0, str(ROOT))
import incremental as inc

DEFAULT = Path(__file__).with_name("registry.json")
LIMIT = 1024 * 1024


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def registry(location, private=False):
    url = urlsplit(str(location))
    if private or (url.scheme and not Path(location).drive):
        if url.scheme != "https" or not url.hostname or url.username is not None or url.query or url.fragment:
            raise ValueError("use a trusted HTTPS registry without embedded credentials")
        request = Request(str(location))
        if private:
            request.add_header("Authorization", "Bearer " + os.environ["MEGA_REGISTRY_TOKEN"])
        stream = build_opener(NoRedirect()).open(request, timeout=10)
    else:
        stream = Path(location).open("rb")
    with stream:
        data = stream.read(LIMIT + 1)
    if len(data) > LIMIT:
        raise ValueError("registry too large")
    return json.loads(data)


def version(text):
    if not re.fullmatch(r"(?:0|[1-9][0-9]*)(?:\.(?:0|[1-9][0-9]*)){2}", text):
        raise ValueError(f"expected stable version: {text}")
    return tuple(map(int, text.split(".")))


def accepts(spec, candidate):
    low = version(spec.removeprefix("^"))
    current = version(candidate)
    if not spec.startswith("^"):
        return current == low
    prefix = 1 if low[0] else 2 if low[1] else 3
    return current >= low and current[:prefix] == low[:prefix]


def resolve(index, roots):
    budget = 5000
    conflicts = set()

    def search(chosen, requirements):
        nonlocal budget
        budget -= 1
        if budget < 0 or len(chosen) > 100:
            raise ValueError("resolution budget exceeded")
        for name, spec in requirements:
            if not inc.NAME.fullmatch(name):
                raise ValueError("invalid package name")
            if name in chosen and not accepts(spec, chosen[name]):
                conflicts.add(name)
                return None
        pending = sorted({n for n, _ in requirements} - chosen.keys())
        if not pending:
            try:
                TopologicalSorter({n: index[n][v]["deps"] for n, v in chosen.items()}).prepare()
            except ValueError:
                conflicts.add("cycle")
                return None
            return chosen
        name = pending[0]
        for v in sorted(index.get(name, {}), key=version, reverse=True):
            if all(accepts(s, v) for n, s in requirements if n == name):
                deps = index[name][v]["deps"]
                result = search({**chosen, name: v}, requirements + list(deps.items()))
                if result is not None:
                    return result
        conflicts.add(name)
        return None

    result = search({}, list(roots.items()))
    if result is None:
        raise ValueError("dependency conflict or missing package: " + ", ".join(sorted(conflicts)))
    return result


def atomic(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    file = NamedTemporaryFile(dir=path.parent, delete=False)
    tmp = Path(file.name)
    try:
        with file:
            file.write(data)
        tmp.replace(path)
    finally:
        tmp.unlink(missing_ok=True)


def checksum(data):
    return hashlib.sha256(data).hexdigest()


def sync(folder, action="install", package=None, location=DEFAULT, offline=False, private=False):
    folder = Path(folder)
    lock = folder / "mega.lock.json"
    previous = json.loads(lock.read_text()) if lock.exists() else None
    roots = dict(previous["roots"]) if previous else {}
    if action == "add":
        name, spec = package.split("@")
        roots[name] = spec
    elif action == "remove":
        del roots[package]
    elif not previous:
        raise ValueError("add a package first")
    frozen = action in ("install", "remove")
    if offline and not frozen:
        raise ValueError("offline mode requires locked versions")
    if frozen:
        index = {n: {p["version"]: p} for n, p in previous["packages"].items()}
    else:
        index = registry(location, private)
    choices = resolve(index, roots)
    if action == "install" and set(choices) != set(previous["packages"]):
        raise ValueError("inconsistent lock")
    packages, sources = {}, {}
    remote = None
    for name, v in choices.items():
        record = index[name][v]
        if frozen:
            sha = record["sha256"]
            if not re.fullmatch("[a-f0-9]{64}", sha):
                raise ValueError("invalid digest")
            path = folder / "cache" / sha
            raw = path.read_bytes() if path.exists() else b""
            if checksum(raw) != sha:
                if offline:
                    raise ValueError(f"{name}: missing or corrupt cache")
                if remote is None:
                    remote = registry(location, private)
                raw = remote[name][v]["source"].encode()
                if checksum(raw) != sha:
                    raise ValueError(f"{name}: locked digest mismatch")
                atomic(path, raw)
        else:
            raw = record["source"].encode()
            sha = checksum(raw)
            if sha != record["sha256"]:
                raise ValueError(f"{name}: registry digest mismatch")
            atomic(folder / "cache" / sha, raw)
        sources[name] = raw.decode()
        imports = {t.text for t in inc.compiler.lex(sources[name]) if inc.NAME.fullmatch(t.text)}
        if imports != set(record["deps"]):
            raise ValueError(f"{name}: manifest imports differ from source")
        packages[name] = dict(version=v, deps=record["deps"], sha256=sha)
    artifacts, rebuilt = inc.build(sources, folder / "build") if sources else ({}, [])
    state = dict(roots=roots, packages=packages)
    if state != previous:
        atomic(lock, (json.dumps(state, sort_keys=True, indent=2) + "\n").encode())
    return dict(versions=choices, rebuilt=rebuilt, values={n: a["value"] for n, a in artifacts.items()})


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["add", "install", "update", "remove"])
    parser.add_argument("package", nargs="?")
    parser.add_argument("--project", type=Path, default=Path(".mega"))
    parser.add_argument("--registry", default=DEFAULT)
    parser.add_argument("--private", action="store_true")
    parser.add_argument("--offline", action="store_true")
    args = parser.parse_args()
    if (args.action in ("add", "remove")) != bool(args.package):
        parser.error("add requires name@version, remove requires name")
    try:
        print(json.dumps(sync(args.project, args.action, args.package, args.registry,
                              args.offline, args.private), sort_keys=True))
    except (ValueError, OSError, KeyError, TypeError, AttributeError) as error:
        parser.error(str(error))
