from __future__ import annotations

import os
import shutil
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Tuple

_SHARED_PREFIXES = ("/Applications/Xcode.app", "/opt/homebrew", "/usr/local")
_SYSTEM_PREFIXES = ("/usr/bin", "/bin", "/usr/lib", "/System")


@dataclass(frozen=True)
class Toolchains:
    binaries: Dict[str, str] = field(default_factory=dict)
    path_dirs: Tuple[str, ...] = ()
    read_roots: Tuple[str, ...] = ()
    env: Dict[str, str] = field(default_factory=dict)


def _read_root(binary: Path) -> str:
    resolved = str(binary.resolve())
    for prefix in _SHARED_PREFIXES:
        if resolved.startswith(prefix + "/"):
            return prefix
    if resolved.startswith(_SYSTEM_PREFIXES):
        return ""
    return str(Path(resolved).parent.parent)


def _java_home() -> str:
    if os.environ.get("JAVA_HOME"):
        return os.environ["JAVA_HOME"]
    if Path("/usr/libexec/java_home").exists():
        found = subprocess.run(["/usr/libexec/java_home"], capture_output=True, text=True)
        if found.returncode == 0:
            return found.stdout.strip()
    javac = shutil.which("javac")
    return str(Path(javac).resolve().parent.parent) if javac else ""


def detect() -> Toolchains:
    # sys.executable bypasses the macOS /usr/bin/python3 shim, which cannot run inside a sandbox.
    binaries = {"python": sys.executable}
    env: Dict[str, str] = {}
    java_home = _java_home()
    if java_home and (Path(java_home) / "bin/javac").exists():
        binaries["java"] = str(Path(java_home) / "bin/java")
        binaries["javac"] = str(Path(java_home) / "bin/javac")
        env["JAVA_HOME"] = java_home
    for name in ("node", "go"):
        found = shutil.which(name)
        if found:
            binaries[name] = found
    if "go" in binaries:
        goroot = subprocess.run([binaries["go"], "env", "GOROOT"], capture_output=True, text=True, check=True)
        env["GOROOT"] = goroot.stdout.strip()

    path_dirs: List[str] = []
    roots: List[str] = []
    for binary in binaries.values():
        path_dirs.append(str(Path(binary).parent))
        roots.append(_read_root(Path(binary)))
    roots += [env.get("JAVA_HOME", ""), env.get("GOROOT", "")]
    path_dirs += ["/usr/bin", "/bin"]
    return Toolchains(
        binaries=binaries,
        path_dirs=tuple(dict.fromkeys(path_dirs)),
        read_roots=tuple(dict.fromkeys(str(Path(root).resolve()) for root in roots if root)),
        env=env,
    )


def run_env(tools: Toolchains, tmp: Path) -> Dict[str, str]:
    env = {
        "PATH": os.pathsep.join(tools.path_dirs),
        "TMPDIR": str(tmp),
        "TMPPREFIX": str(tmp / "zsh"),  # zsh puts here-documents under /tmp otherwise
        "LANG": "en_US.UTF-8",
        "PYTHONDONTWRITEBYTECODE": "1",
        "GOCACHE": str(tmp / "gocache"),
        "GOPATH": str(tmp / "gopath"),
        "GOENV": "off",
        "GOPROXY": "off",
        "GOTOOLCHAIN": "local",
    }
    env.update(tools.env)
    return env
