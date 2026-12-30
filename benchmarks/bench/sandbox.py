from __future__ import annotations

import sys
from pathlib import Path
from typing import List, Sequence

SANDBOX_EXEC = "/usr/bin/sandbox-exec"
_PRIVATE = ("/Users", "/private/tmp", "/private/var/folders")


class SandboxUnavailable(RuntimeError):
    pass


def available() -> bool:
    return sys.platform == "darwin" and Path(SANDBOX_EXEC).exists()


def _subpaths(paths: Sequence[str]) -> str:
    return " ".join('(subpath "{}")'.format(p.replace("\\", "\\\\").replace('"', '\\"')) for p in paths)


_LOOPBACK = (
    '(allow network-bind (local ip "localhost:*"))'
    '(allow network-inbound (local ip "localhost:*"))'
    '(allow network-outbound (remote ip "localhost:*"))'
)


def wrap(command: Sequence[str], writable: Path, read_roots: Sequence[str], loopback: bool = False) -> List[str]:
    """Run agent-written code without network, private files or writes outside `writable`.

    `loopback` lets the code serve and connect on this machine, including to services already listening.
    """
    if not available():
        raise SandboxUnavailable("grading agent output needs macOS sandbox-exec")
    work = str(writable.resolve())
    profile = (
        "(version 1)(allow default)(deny network*)"
        f"{_LOOPBACK if loopback else ''}"
        f'(deny file-write*)(allow file-write* {_subpaths([work])} (literal "/dev/null"))'
        f"(deny file-read-data {_subpaths(_PRIVATE)})"
        f"(allow file-read-data {_subpaths([work, *read_roots])})"
    )
    return [SANDBOX_EXEC, "-p", profile, *command]
