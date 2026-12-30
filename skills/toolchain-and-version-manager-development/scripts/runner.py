"""Installed entry point. Only the bundled compiler evaluates expressions."""
import json
import os
from pathlib import Path
import sys

folder = Path(__file__).resolve().parent
sys.path.insert(0, str(folder))
import compiler

base = json.loads((folder / "base.json").read_text(encoding="ascii"))
program = compiler.compile_expression(sys.argv[1], {"base"})
print(json.dumps({"version": os.environ["MEGA_VERSION"],
                  "result": compiler.execute(program, {"base": base})}))
