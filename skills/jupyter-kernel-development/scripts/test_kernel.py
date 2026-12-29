import os
from pathlib import Path
import tempfile
import unittest

import nbformat
from nbclient import NotebookClient
from jupyter_client import KernelManager
from kernel import NAME, install


class NotebookTest(unittest.TestCase):
    def test_roundtrip(self):
        with tempfile.TemporaryDirectory() as folder:
            os.environ["JUPYTER_PATH"] = str(Path(folder, "share", "jupyter"))
            install(folder)
            book = nbformat.read("example.ipynb", as_version=4)
            NotebookClient(book, timeout=15, kernel_name=NAME).execute()
            nbformat.validate(book)
            self.assertEqual(book.cells[1].outputs[0].data["text/plain"], "42")
            data = book.cells[2].outputs[0].data
            self.assertIn("<td>21</td>", data["text/html"])
            self.assertIn("<rect", data["image/svg+xml"])
            km = KernelManager(kernel_name=NAME)
            km.start_kernel()
            try:
                client = km.client()
                client.start_channels()
                try:
                    client.wait_for_ready(timeout=15)
                    for expr, status in [("total=5", "ok"), ("total=run()", "error"),
                                         ("(", "error"), ("total", "ok")]:
                        reply = client.execute(expr, reply=True, timeout=10)
                        self.assertEqual(reply["content"]["status"], status)
                    self.assertIn("total", client.complete("tot", reply=True, timeout=10)["content"]["matches"])
                    inspect = client.inspect("total", 3, reply=True, timeout=10)
                    self.assertEqual(inspect["content"]["data"]["text/plain"], "5")
                    km.restart_kernel(now=True)
                    client.wait_for_ready(timeout=15)
                    self.assertFalse(client.inspect("total", 3, reply=True, timeout=10)["content"]["found"])
                finally:
                    client.stop_channels()
            finally:
                km.shutdown_kernel(now=True)


if __name__ == "__main__":
    unittest.main()
