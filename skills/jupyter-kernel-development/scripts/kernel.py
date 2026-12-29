"""Local Jupyter kernel for the sibling skill's integer REPL."""
import html
import json
from pathlib import Path
import re
import sys
import tempfile

from ipykernel.kernelbase import Kernel
from jupyter_client.kernelspec import KernelSpecManager

HERE = Path(__file__).resolve()
REPL = HERE.parents[2] / "repl-and-interactive-console-development" / "scripts"
if not (REPL / "console_demo.py").is_file():
    sys.exit("Install repl-and-interactive-console-development alongside this skill.")
sys.path.insert(0, str(REPL))
from console_demo import Session

NAME = "mega-integers"


def install(prefix):
    if (Path(prefix) / "share" / "jupyter" / "kernels" / NAME).exists():
        raise FileExistsError("Kernel already installed in this environment")
    spec = dict(argv=[sys.executable, "-I", "-B", str(HERE), "-f", "{connection_file}"],
                display_name="Mega Integers", language=NAME, interrupt_mode="signal")
    with tempfile.TemporaryDirectory() as folder:
        Path(folder, "kernel.json").write_text(json.dumps(spec), encoding="utf8")
        return KernelSpecManager().install_kernel_spec(folder, NAME, prefix=prefix)


def render(values):
    rows = []
    bars = []
    for i, (key, value) in enumerate(sorted(values.items())):
        rows.append(f"<tr><th>{html.escape(key)}</th><td>{value}</td></tr>")
        width = min(100, abs(value))
        start = 100 - width if value < 0 else 100
        bars.append(f'<rect x="{start}" y="{16*i}" width="{width}" height="12" fill="teal"/>')
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="200" height="{max(1, len(rows))*16}">'
    return {"text/plain": str(values), "text/html": "<table>" + "".join(rows) + "</table>",
            "image/svg+xml": svg + "".join(bars) + "</svg>"}


class IntegerKernel(Kernel):
    implementation = NAME
    implementation_version = "1.0"
    language = NAME
    language_version = "1"
    language_info = dict(name=NAME, mimetype="text/plain", file_extension=".mint", version="1")
    banner = "Integer expressions, assignments, :vars and :reset"

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.runtime = Session()

    def do_execute(self, code, silent, store_history=True, user_expressions=None,
                   allow_stdin=False, **kwargs):
        count = self.execution_count
        try:
            if len(code) > 512:
                raise ValueError("cell too long")
            source = code.strip()
            if source:
                result = self.runtime.submit(source)
                if result is None:
                    self.runtime.submit(":cancel")
                    raise ValueError("incomplete cell")
                if not silent:
                    data = render(self.runtime.values) if source == ":vars" else {"text/plain": result}
                    self.send_response(self.iopub_socket, "execute_result",
                                       dict(execution_count=count, data=data, metadata={}))
        except (SyntaxError, ValueError, ZeroDivisionError, KeyboardInterrupt) as error:
            self.runtime.submit(":cancel")
            info = dict(ename=type(error).__name__, evalue=str(error), traceback=[str(error)])
            if not silent:
                self.send_response(self.iopub_socket, "error", info)
            return dict(status="error", execution_count=count, **info)
        return dict(status="ok", execution_count=count, payload=[], user_expressions={})

    def do_complete(self, code, cursor_pos):
        prefix = re.search(r"[:a-zA-Z_0-9]*$", code[:cursor_pos]).group()
        return dict(status="ok", matches=self.runtime.complete(prefix),
                    cursor_start=cursor_pos-len(prefix), cursor_end=cursor_pos, metadata={})

    def do_inspect(self, code, cursor_pos, detail_level=0, omit_sections=()):
        for match in re.finditer(r"[A-Za-z_]\w*", code):
            if match.start() <= cursor_pos <= match.end() and match.group() in self.runtime.values:
                data = {"text/plain": str(self.runtime.values[match.group()])}
                return dict(status="ok", found=True, data=data, metadata={})
        return dict(status="ok", found=False, data={}, metadata={})


if __name__ == "__main__":
    if sys.argv[1:] == ["--install"]:
        print(install(sys.prefix))
    else:
        from ipykernel.kernelapp import IPKernelApp
        IPKernelApp.launch_instance(kernel_class=IntegerKernel)
