"""Incrementally compile named integer expressions into position-free stack IR."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from graphlib import TopologicalSorter
from hashlib import sha256
import json
from pathlib import Path
import re
import sys
from tempfile import NamedTemporaryFile

ROOT = Path(__file__).resolve().parents[2] / "compiler-and-transpiler-development" / "scripts"
if not (ROOT / "compiler.py").is_file():
    sys.exit("Install compiler-and-transpiler-development alongside this skill.")
sys.path.insert(0, str(ROOT))
import compiler

NAME = re.compile(r"[A-Za-z_][A-Za-z_0-9]*")
VERSION = sha256(Path(compiler.__file__).read_bytes() + Path(__file__).read_bytes()).hexdigest()


def digest(data):
    return sha256(json.dumps(data, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def read_cache(path):
    try:
        record = json.loads(path.read_bytes())
        if isinstance(record, dict) and isinstance(record.get("modules"), dict):
            return record["modules"]
    except (FileNotFoundError, ValueError, RecursionError):
        pass
    return {}


def publish(path, entries):
    path.parent.mkdir(parents=True, exist_ok=True)
    stream = NamedTemporaryFile(dir=path.parent, delete=False)
    temp = Path(stream.name)
    try:
        with stream:
            stream.write(json.dumps({"modules": entries}, sort_keys=True).encode())
        temp.replace(path)
    finally:
        temp.unlink(missing_ok=True)


def build(sources, directory, *, clean=False, workers=4):
    if not isinstance(sources, dict) or not sources or not 1 <= workers <= 16:
        raise ValueError("expected a module map and 1..16 workers")
    path = Path(directory) / "ms-incremental-v1.json"
    previous = {} if clean else read_cache(path)
    tokens, deps = {}, {}
    for name, text in sources.items():
        if not NAME.fullmatch(name) or not isinstance(text, str):
            raise ValueError("invalid module")
        tokens[name] = [t.text for t in compiler.lex(text) if t.text]
        deps[name] = {t for t in tokens[name] if NAME.fullmatch(t)}
        missing = deps[name] - sources.keys()
        if missing:
            raise ValueError(f"{name}: missing {sorted(missing)}")
    graph = TopologicalSorter(deps)
    graph.prepare()
    entries, rebuilt = {}, []

    def compile_one(name):
        bindings = {d: entries[d]["artifact"]["value"] for d in deps[name]}
        key = digest([VERSION, name, tokens[name], bindings])
        old = previous.get(name)
        if isinstance(old, dict) and old.get("key") == key:
            artifact = old.get("artifact")
            if (isinstance(artifact, dict) and type(artifact.get("value")) is int
                    and isinstance(artifact.get("ir"), list)
                    and old.get("checksum") == digest([key, artifact])):
                return old, False
        try:
            program = compiler.compile_expression(sources[name], bindings)
            value = compiler.execute(program, bindings)
        except compiler.Diagnostic as exc:
            raise ValueError(f"{name}: {exc}") from exc
        # Bind imports now. Positions are deliberately absent from reusable IR.
        ir = [["PUSH", bindings[i.operand]] if i.opcode == "LOAD" else [i.opcode, i.operand]
              for i in program]
        artifact = dict(value=value, ir=ir)
        return dict(key=key, artifact=artifact, checksum=digest([key, artifact])), True

    with ThreadPoolExecutor(max_workers=workers) as pool:
        while graph.is_active():
            batch = sorted(graph.get_ready())
            results = list(pool.map(compile_one, batch))
            for name, (entry, changed) in zip(batch, results):
                entries[name] = entry
                if changed:
                    rebuilt.append(name)
            graph.done(*batch)
    if entries != previous:
        publish(path, entries)
    return {name: entry["artifact"] for name, entry in entries.items()}, rebuilt


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("project", type=Path)
    parser.add_argument("cache", type=Path)
    parser.add_argument("--clean", action="store_true")
    parser.add_argument("--workers", type=int, default=4)
    args = parser.parse_args()
    modules, changed = build(json.loads(args.project.read_text(encoding="utf8")), args.cache,
                             clean=args.clean, workers=args.workers)
    print(json.dumps(dict(rebuilt=changed, values={k: v["value"] for k, v in modules.items()})))
