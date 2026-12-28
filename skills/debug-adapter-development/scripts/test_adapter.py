import json
import subprocess
import sys
import unittest

from adapter import SOURCE


class Protocol(unittest.TestCase):
    def read(self):
        stream = self.proc.stdout
        length = int(stream.readline().split(b":")[1])
        self.assertEqual(stream.readline(), b"\r\n")
        return json.loads(stream.read(length))

    def call(self, command, ok=True, **args):
        self.seq += 1
        data = json.dumps(dict(seq=self.seq, type="request", command=command, arguments=args)).encode()
        self.proc.stdin.write(f"Content-Length: {len(data)}\r\n\r\n".encode() + data)
        self.proc.stdin.flush()
        reply = self.read()
        self.assertEqual(reply["request_seq"], self.seq)
        self.assertEqual(reply["success"], ok, reply)
        return reply.get("body")

    def test_session(self):
        self.seq = 0
        with subprocess.Popen([sys.executable, "adapter.py"], stdin=subprocess.PIPE,
                              stdout=subprocess.PIPE) as self.proc:
            self.call("initialize", adapterID="counter")
            self.call("attach", ok=False)
            self.call("launch")
            self.assertEqual(self.read()["event"], "initialized")
            points = self.call("setBreakpoints", source=dict(path=SOURCE), breakpoints=[
                dict(line=1, condition="x == 9"), dict(line=2, condition="x == 1"),
                dict(line=3, condition="run()"), dict(line=4)])
            self.assertEqual([p["verified"] for p in points["breakpoints"]], [True, True, False, False])
            self.call("configurationDone")
            self.assertEqual(self.read()["body"]["reason"], "breakpoint")
            thread = self.call("threads")["threads"][0]["id"]
            frame = self.call("stackTrace", threadId=thread)["stackFrames"][0]
            self.assertEqual(frame["line"], 2)
            ref = self.call("scopes", frameId=frame["id"])["scopes"][0]["variablesReference"]
            self.assertEqual(self.call("variables", variablesReference=ref)["variables"][0]["value"], "1")
            self.call("evaluate", expression="run()", ok=False)
            self.call("next", threadId=thread)
            self.assertEqual(self.read()["body"]["reason"], "step")
            self.call("variables", variablesReference=ref, ok=False)
            self.assertEqual(self.call("evaluate", expression="x")["result"], "3")
            self.call("continue", threadId=thread)
            self.assertEqual(self.read()["event"], "terminated")
            self.call("disconnect")
            self.assertEqual(self.proc.wait(timeout=3), 0)


if __name__ == "__main__":
    unittest.main()
