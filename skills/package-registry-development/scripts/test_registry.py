from contextlib import closing
import os
from pathlib import Path
import sqlite3
import subprocess
import tempfile
import threading
import unittest
from unittest.mock import patch
from urllib.error import HTTPError
from urllib.request import Request, build_opener

from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from registry import canonical, pm, serve


class Registry(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        home = Path(temp.name)
        self.db, self.project = home / "registry.db", home / "project"
        cert, key = home / "cert.pem", home / "key.pem"
        subprocess.run(["openssl", "req", "-x509", "-newkey", "rsa:2048", "-nodes",
                        "-days", "1", "-subj", "/CN=localhost", "-addext", "subjectAltName=IP:127.0.0.1",
                        "-keyout", key, "-out", cert], check=True, capture_output=True, timeout=15)
        self.signer = Ed25519PrivateKey.generate()
        policies = {org: dict(public=org == "open", key=self.signer.public_key().public_bytes_raw().hex(),
                              writer=pm.checksum((org+"-write").encode()), reader=pm.checksum((org+"-read").encode()))
                    for org in ("team", "open")}
        server = serve(self.db, policies, cert, key, 0)
        self.url = f"https://127.0.0.1:{server.server_port}"
        thread = threading.Thread(target=server.serve_forever, args=(0.02,), daemon=True)
        thread.start()
        self.addCleanup(server.server_close)
        self.addCleanup(thread.join, 3)
        self.addCleanup(server.shutdown)
        env = patch.dict(os.environ, SSL_CERT_FILE=str(cert), MEGA_REGISTRY_TOKEN="team-read", no_proxy="127.0.0.1")
        env.start()
        self.addCleanup(env.stop)

    def publish(self, name="base", version="1.0.0", source="20", deps=None, org="team", token=None, bad=False):
        body = canonical(dict(org=org, name=name, version=version, source=source, deps=deps or {}))
        signature = self.signer.sign(body + (b"!" if bad else b"")).hex()
        headers = {"X-Signature": signature, "Authorization": "Bearer " + (token or org+"-write")}
        try:
            with build_opener().open(Request(self.url+"/"+org+"/packages", body, headers), timeout=5) as response:
                return response.status
        except HTTPError as error:
            error.close()
            return error.code

    def test_lifecycle(self):
        self.assertEqual(self.publish(), 201)
        self.assertEqual(self.publish("answer", source="base*2", deps={"base": "^1.0.0"}), 201)
        url = self.url + "/team/index"
        added = pm.sync(self.project, "add", "answer@^1.0.0", url, private=True)
        self.assertEqual(added["values"]["answer"], 40)
        self.assertEqual(self.publish(version="1.1.0", source="21"), 201)
        self.assertEqual(pm.sync(self.project, "update", location=url, private=True)["values"]["answer"], 42)
        self.assertEqual(pm.sync(self.project, offline=True)["rebuilt"], [])
        self.assertEqual(list(pm.registry(self.url+"/team/search/ans", True)), ["answer"])

    def test_policy_and_audit(self):
        self.assertEqual(self.publish(token="team-read"), 403)
        self.assertEqual(self.publish(token="open-write"), 403)
        self.assertEqual(self.publish(bad=True), 400)
        self.assertEqual(self.publish(org="open"), 201)
        self.assertEqual(self.publish(org="open", source="999"), 409)
        self.assertIn("base", pm.registry(self.url+"/open/index"))
        with self.assertRaises(HTTPError) as err:
            pm.registry(self.url+"/team/index")
        self.assertEqual(err.exception.code, 403)
        self.assertEqual(pm.registry(self.url+"/team/index", True), {})
        with closing(sqlite3.connect(self.db)) as db:
            self.assertEqual(db.execute("SELECT org,name FROM audit").fetchall(), [("open","base")])


if __name__ == "__main__":
    unittest.main()
