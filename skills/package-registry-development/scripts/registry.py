"""Loopback HTTPS registry for the sibling package manager."""
import argparse
from contextlib import closing
import hmac
from http.server import BaseHTTPRequestHandler, HTTPServer
import json
from pathlib import Path
import re
import sqlite3
import ssl
import sys

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey

ROOT = Path(__file__).resolve().parents[2] / "package-manager-development" / "scripts"
sys.path.insert(0, str(ROOT))
import manager as pm


def canonical(data):
    return json.dumps(data, sort_keys=True, separators=(",", ":")).encode()


def verify(org, doc, key, signature):
    if not isinstance(doc, dict) or set(doc) != {"org", "name", "version", "source", "deps"} or doc["org"] != org:
        raise ValueError("bad manifest")
    if not isinstance(doc["version"], str) or not pm.inc.NAME.fullmatch(doc["name"]) or not isinstance(doc["deps"], dict):
        raise ValueError("bad package")
    pm.version(doc["version"])
    for name, spec in doc["deps"].items():
        if not isinstance(spec, str) or not pm.inc.NAME.fullmatch(name):
            raise ValueError("bad dependency")
        pm.version(spec.removeprefix("^"))
    if not isinstance(doc["source"], str):
        raise ValueError("bad source")
    pm.inc.compiler.compile_expression(doc["source"], doc["deps"])
    imports = {t.text for t in pm.inc.compiler.lex(doc["source"]) if pm.inc.NAME.fullmatch(t.text)}
    if imports != set(doc["deps"]):
        raise ValueError("bad imports")
    key.verify(bytes.fromhex(signature), canonical(doc))


def index(db, org, policy, prefix=""):
    result = {}
    rows = db.execute("SELECT doc, sig FROM releases WHERE org=? AND name GLOB ? ORDER BY name, version",
                      (org, prefix + "*"))
    for body, signature in rows:
        doc = json.loads(body)
        verify(org, doc, policy["key"], signature)
        result.setdefault(doc["name"], {})[doc["version"]] = dict(
            source=doc["source"], deps=doc["deps"], sha256=pm.checksum(doc["source"].encode()))
    return canonical(result)


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def reply(self, status, content=b"{}"):
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Cache-Control", "private, no-store")
        self.send_header("Content-Length", str(len(content)))
        self.end_headers()
        self.wfile.write(content)

    def dispatch(self, writing):
        match = re.fullmatch(r"/([A-Za-z0-9_]+)/(packages|index|search/([A-Za-z0-9_]+))", self.path)
        if not match or writing != (match[2] == "packages"):
            return self.reply(404)
        org = match[1]
        policy = self.server.policies.get(org)
        if not policy:
            return self.reply(404)
        auth = self.headers.get("Authorization", "")
        digest = pm.checksum(auth[7:].encode()) if auth.startswith("Bearer ") and auth[7:] else ""
        writer = bool(digest) and hmac.compare_digest(digest, policy["writer"])
        reader = bool(digest) and hmac.compare_digest(digest, policy["reader"])
        if not writer and (writing or not (reader or policy["public"])):
            return self.reply(403)
        with closing(sqlite3.connect(self.server.database)) as db:
            if not writing:
                try:
                    body = index(db, org, policy, match[3] or "")
                except (ValueError, InvalidSignature, TypeError, KeyError):
                    return self.reply(500)
                return self.reply(200, body)
            try:
                size = int(self.headers.get("Content-Length", "0"))
                if not 0 < size <= 16384 or "Transfer-Encoding" in self.headers:
                    return self.reply(413)
                doc = json.loads(self.rfile.read(size))
                sig = self.headers.get("X-Signature", "")
                verify(org, doc, policy["key"], sig)
            except (AttributeError, TypeError, ValueError, RecursionError, InvalidSignature):
                return self.reply(400)
            try:
                with db:
                    identity = org, doc["name"], doc["version"]
                    db.execute("INSERT INTO releases VALUES (?,?,?,?,?)", (*identity, canonical(doc), sig))
                    db.execute("INSERT INTO audit(org,name,version,digest) VALUES (?,?,?,?)",
                               (*identity, pm.checksum(canonical(doc))))
                    if len(index(db, org, policy)) > pm.LIMIT:
                        raise OverflowError
            except sqlite3.IntegrityError:
                return self.reply(409)
            except OverflowError:
                return self.reply(413)
            return self.reply(201)

    def do_GET(self):
        self.dispatch(False)

    def do_POST(self):
        self.dispatch(True)


def serve(database, policies, cert, key, port=8443):
    checked = {}
    for org, p in policies.items():
        if type(p["public"]) is not bool or not all(
                re.fullmatch("[0-9a-f]{64}", p[k]) for k in ("reader", "writer")):
            raise ValueError("invalid policy")
        checked[org] = dict(p, key=Ed25519PublicKey.from_public_bytes(bytes.fromhex(p["key"])))
    with closing(sqlite3.connect(database)) as db:
        db.executescript("""
          CREATE TABLE IF NOT EXISTS releases(org TEXT, name TEXT, version TEXT,
            doc BLOB, sig TEXT, PRIMARY KEY(org,name,version));
          CREATE TABLE IF NOT EXISTS audit(org TEXT,name TEXT,version TEXT,
            digest TEXT,created TEXT DEFAULT CURRENT_TIMESTAMP);
        """)
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.load_cert_chain(cert, key)
    server = HTTPServer(("127.0.0.1", port), Handler)
    server.policies, server.database = checked, database
    server.socket = context.wrap_socket(server.socket, server_side=True)
    return server


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    for arg in ("database", "policies", "cert", "key"):
        parser.add_argument(arg, type=Path)
    args = parser.parse_args()
    with serve(args.database, json.loads(args.policies.read_text()), args.cert, args.key) as server:
        server.serve_forever()
