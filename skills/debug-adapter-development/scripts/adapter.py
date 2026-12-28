"""Local DAP teaching adapter. Only the built-in counter can run."""
import itertools
import json
import re
import sys
from pathlib import Path

SOURCE = str(Path(__file__).with_name("counter.demo").resolve())
STEPS = (1, 2, 3)
seq = itertools.count(1)


def send(**message):
    data = json.dumps(dict(seq=next(seq), **message)).encode()
    sys.stdout.buffer.write(f"Content-Length: {len(data)}\r\n\r\n".encode() + data)
    sys.stdout.buffer.flush()


def receive():
    stream = sys.stdin.buffer
    size = 0
    while True:
        line = stream.readline(1024)
        if not line:
            return None
        if line == b"\r\n":
            break
        if line.lower().startswith(b"content-length:"):
            size = int(line.split(b":", 1)[1])
    if not 0 < size <= 1048576:
        raise ValueError("Invalid frame")
    return json.loads(stream.read(size))


class Counter:
    state = "new"
    pc = value = 0

    def __init__(self):
        self.points = {}

    def advance(self, action):
        if action != "configurationDone":
            self.value += STEPS[self.pc]
            self.pc += 1
        while self.pc < len(STEPS):
            line = self.pc + 1
            hit = line in self.points and self.points[line] in (None, self.value)
            if hit or action == "next":
                self.state = "paused"
                send(type="event", event="stopped", body=dict(
                    reason="breakpoint" if hit else "step", threadId=1, allThreadsStopped=True))
                return
            self.value += STEPS[self.pc]
            self.pc += 1
        self.state = "done"
        send(type="event", event="terminated", body={})

    def request(self, cmd, a):
        if cmd == "disconnect":
            return {}
        if cmd == "initialize" and self.state == "new":
            if any(a.get(k) is False for k in ("linesStartAt1", "columnsStartAt1")):
                raise ValueError("Requires one-based positions")
            self.state = "ready"
            return dict(supportsConfigurationDoneRequest=True,
                        supportsConditionalBreakpoints=True, supportsEvaluateForHovers=True)
        if cmd == "launch" and self.state == "ready":
            self.state = "config"
            return {}
        if self.state not in ("config", "paused"):
            raise ValueError("Invalid session state")
        if cmd == "setBreakpoints":
            points, results = {}, []
            for bp in a["breakpoints"]:
                line = bp["line"]
                cond = bp.get("condition", "")
                match = re.fullmatch(r"x\s*==\s*([0-9]{1,6})", cond)
                valid = (a["source"].get("path") == SOURCE and type(line) is int
                         and 1 <= line <= len(STEPS) and (not cond or match is not None)
                         and not bp.get("hitCondition") and not bp.get("logMessage"))
                results.append(dict(verified=valid, line=line))
                if valid:
                    points[line] = int(match[1]) if match else None
            if a["source"].get("path") == SOURCE:
                self.points = points
            return dict(breakpoints=results)
        if cmd == "configurationDone" and self.state == "config":
            return {}
        if cmd == "threads":
            return dict(threads=[dict(id=1, name="main")])
        if self.state != "paused" or a.get("threadId", 1) != 1:
            raise ValueError("Expected paused main thread")
        ref = self.pc + 1
        if cmd == "stackTrace":
            return dict(stackFrames=[dict(id=ref, name="main", line=ref, column=1,
                                          source=dict(path=SOURCE, name="counter.demo"))], totalFrames=1)
        if cmd == "scopes" and a["frameId"] == ref:
            return dict(scopes=[dict(name="Locals", variablesReference=ref, expensive=False)])
        if cmd == "variables" and a["variablesReference"] == ref:
            return dict(variables=[dict(name="x", value=str(self.value), variablesReference=0)])
        if cmd == "evaluate" and a["expression"] == "x" and a.get("frameId", ref) == ref:
            return dict(result=str(self.value), variablesReference=0)
        if cmd in ("next", "continue"):
            return {}
        raise ValueError("Unsupported request, expression or stale reference")


if __name__ == "__main__":
    session = Counter()
    while (req := receive()) is not None:
        command = req["command"]
        response = dict(type="response", command=command, request_seq=req["seq"])
        try:
            body = session.request(command, req.get("arguments", {}))
        except (KeyError, TypeError, ValueError) as error:
            send(**response, success=False, message=str(error))
            continue
        send(**response, success=True, body=body)
        if command == "launch":
            send(type="event", event="initialized", body={})
        elif command in ("configurationDone", "next", "continue"):
            session.advance(command)
        elif command == "disconnect":
            break
