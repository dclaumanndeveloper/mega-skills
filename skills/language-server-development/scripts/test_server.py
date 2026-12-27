"""Exercise the actual Node process using framed LSP messages."""
import json
import subprocess
import threading
import unittest


class ProtocolTest(unittest.TestCase):
    def test_session(self):
        with subprocess.Popen(["node", "server.cjs", "--stdio"], stdin=subprocess.PIPE,
                              stdout=subprocess.PIPE) as server:
            timer = threading.Timer(15, server.kill)
            timer.start()
            try:
                self.session(server)
            finally:
                timer.cancel()
                if server.poll() is None:
                    server.kill()

    def session(self, server):
        diagnostics = []
        sequence = 0

        def send(method, params=None, request=True):
            nonlocal sequence
            msg = dict(jsonrpc="2.0", method=method)
            if params is not None:
                msg["params"] = params
            if request:
                sequence += 1
                msg["id"] = sequence
            data = json.dumps(msg, ensure_ascii=False).encode()
            server.stdin.write(b"Content-Length: %d\r\n\r\n" % len(data) + data)
            server.stdin.flush()
            if not request:
                return
            while True:
                headers = {}
                while (line := server.stdout.readline()) != b"\r\n":
                    self.assertTrue(line, "server closed stdout before responding")
                    key, value = line.decode().split(":", 1)
                    headers[key.lower()] = value.strip()
                reply = json.loads(server.stdout.read(int(headers["content-length"])))
                if reply.get("method") == "textDocument/publishDiagnostics":
                    diagnostics.append(reply["params"])
                if reply.get("id") == sequence:
                    if "error" in reply:
                        raise ValueError(reply["error"]["message"])
                    return reply["result"]

        def notify(method, params=None):
            send(method, params, False)

        doc = dict(uri="file:///sample.demo")
        at = dict(textDocument=doc, position=dict(line=1, character=4))
        caps = {"textDocument": {"codeAction": {"codeActionLiteralSupport": {
            "codeActionKind": {"valueSet": ["quickfix"]}}}}}
        init = send("initialize", dict(processId=None, rootUri=None, capabilities=caps))
        self.assertEqual(init["capabilities"]["textDocumentSync"], 2)
        notify("initialized", {})
        notify("textDocument/didOpen", dict(textDocument=dict(
            **doc, languageId="demo", version=1, text="let cat\r\nuse cat\r\nuse dog")))
        self.assertEqual(send("textDocument/completion", at)[0]["label"], "cat")
        self.assertEqual(send("textDocument/hover", at)["contents"]["value"], "let cat")
        self.assertEqual(send("textDocument/definition", at)["range"]["start"]["line"], 0)
        refs = send("textDocument/references", dict(**at, context=dict(includeDeclaration=False)))
        self.assertEqual(len(refs), 1)
        with self.assertRaisesRegex(ValueError, "conflicting"):
            send("textDocument/rename", dict(**at, newName="dog"))
        edits = send("textDocument/rename", dict(**at, newName="pet"))["changes"][doc["uri"]]
        self.assertEqual([e["range"]["start"]["line"] for e in edits], [0, 1])
        issue, = diagnostics[-1]["diagnostics"]
        self.assertEqual(issue["code"], "undefined")
        fix, = send("textDocument/codeAction", dict(textDocument=doc, range=issue["range"],
                                                     context=dict(diagnostics=[issue])))
        edit, = fix["edit"]["changes"][doc["uri"]]
        self.assertEqual(edit["newText"], "let dog\n")
        notify("textDocument/didChange", dict(textDocument=dict(**doc, version=2),
               contentChanges=[dict(range=edit["range"], text=edit["newText"])]))
        self.assertEqual(len(send("textDocument/completion", at)), 2)
        self.assertEqual(diagnostics[-1], dict(**doc, version=2, diagnostics=[]))
        notify("textDocument/didClose", dict(textDocument=doc))
        self.assertEqual(send("textDocument/completion", at), [])
        send("shutdown")
        notify("exit")
        self.assertEqual(server.wait(timeout=3), 0)


if __name__ == "__main__":
    unittest.main()
