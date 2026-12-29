"""Compare generated functions in one native process, without launch overhead."""
from pathlib import Path
from statistics import median
import subprocess
import tempfile

from native import build

with tempfile.TemporaryDirectory() as tmp:
    for level in ("0", "2"):
        folder = Path(tmp, level)
        build("(x+2)*(x+2)-x*3", folder, level=level)
        subprocess.run(["gcc", "-O2", str(Path(__file__).with_name("bench.c").resolve()),
                        "compute.o", "-o", "bench"], cwd=folder, check=True, timeout=30)
        samples = [float(subprocess.check_output([folder / "bench"], timeout=10)) for _ in range(5)]
        print(f"-O{level}: median {median(samples):.2f} ns/call including loop")
