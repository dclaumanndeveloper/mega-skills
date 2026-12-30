"""Project pins for portable integer compiler + versioned base library bundles."""
import argparse
import json
import os
from pathlib import Path
import platform
import subprocess
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve()
ROOT = HERE.parents[2] / "package-manager-development" / "scripts"
if not (ROOT / "manager.py").is_file():
    sys.exit("Install the package manager, incremental build and compiler skills.")
sys.path.insert(0, str(ROOT))
import manager as pm

PIN = ".mega-version"
HOST = f"{platform.system().lower()}-{platform.machine().lower()}"
COMPILER = Path(pm.inc.compiler.__file__)
RUNNER = HERE.with_name("runner.py")


def validate(version):
    pm.version(version)
    if len(version) > 48:
        raise ValueError("version too long")
    return version


def selected(project):
    project = project.resolve()
    for folder in (project, *project.parents):
        pin = folder / PIN
        if pin.is_file():
            return validate(pin.read_text(encoding="ascii").strip())
    raise ValueError("no project pin")


def install(home, version, registry=pm.DEFAULT, offline=False, private=False):
    version = validate(version)
    cache = home / "downloads" / version
    dest = home / HOST / version
    if dest.exists():
        raise ValueError("already installed")
    if offline or (cache / "mega.lock.json").exists():
        result = pm.sync(cache, location=registry, offline=offline, private=private)
    else:
        result = pm.sync(cache, "add", "base@" + version, registry, private=private)
    if result["versions"]["base"] != version:
        raise ValueError("wrong base version")
    dest.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=dest.parent) as tmp:
        stage = Path(tmp) / "bundle"
        stage.mkdir()
        for source in (COMPILER, RUNNER):
            (stage / source.name).write_bytes(source.read_bytes())
        (stage / "base.json").write_text(json.dumps(result["values"]["base"]), encoding="ascii")
        stage.rename(dest)


def pin(home, project, version):
    if not (home / HOST / validate(version)).is_dir():
        raise ValueError("install version first")
    pm.atomic(project / PIN, (version + "\n").encode("ascii"))


def run(home, project, expression):
    version = selected(project)
    folder = (home / HOST / version).resolve()
    for source in (COMPILER, RUNNER):
        if (folder / source.name).read_bytes() != source.read_bytes():
            raise ValueError("compiler changed, reinstall bundle")
    base = pm.sync(home / "downloads" / version, offline=True)
    if (base["versions"]["base"] != version or
            (folder / "base.json").read_bytes() != json.dumps(base["values"]["base"]).encode()):
        raise ValueError("base mismatch")
    env = {**os.environ, "MEGA_VERSION": version,
           "PATH": str(folder) + os.pathsep + os.environ.get("PATH", "")}
    env.pop("MEGA_REGISTRY_TOKEN", None)
    return subprocess.check_output([sys.executable, "-I", "-B", str(folder / "runner.py"), expression],
                                   env=env, text=True, timeout=10).strip()


def remove(home, version):
    folder = home / HOST / validate(version)
    if folder.is_symlink():
        raise ValueError("unexpected link")
    for name in ("base.json", "runner.py", "compiler.py"):
        (folder / name).unlink(missing_ok=True)
    folder.rmdir()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--home", type=Path, default=Path.home() / ".mega-tools")
    sub = parser.add_subparsers(dest="action", required=True)
    for name in ("install", "update", "pin", "remove"):
        command = sub.add_parser(name)
        command.add_argument("version")
        if name in ("install", "update"):
            command.add_argument("--registry", default=pm.DEFAULT)
            command.add_argument("--private", action="store_true")
            command.add_argument("--offline", action="store_true")
    sub.add_parser("run").add_argument("expression")
    sub.add_parser("current")
    args = parser.parse_args()
    home, project = args.home.resolve(), Path.cwd()
    if args.action in ("install", "update"):
        install(home, args.version, args.registry, args.offline, args.private)
    if args.action in ("pin", "update"):
        pin(home, project, args.version)
    elif args.action == "remove":
        remove(home, args.version)
    elif args.action == "current":
        print(HOST, selected(project))
    elif args.action == "run":
        print(run(home, project, args.expression))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, KeyError, subprocess.SubprocessError) as error:
        sys.exit(str(error))
