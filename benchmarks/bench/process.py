from __future__ import annotations

import os
import signal
import subprocess
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Mapping, Optional, Sequence


@dataclass(frozen=True)
class Completed:
    exit_code: Optional[int]
    stdout: str
    stderr: str
    duration: float

    @property
    def timed_out(self) -> bool:
        return self.exit_code is None


def run(command: Sequence[str], cwd: Path, env: Mapping[str, str], timeout: float) -> Completed:
    started = time.monotonic()
    process = subprocess.Popen(
        list(command), cwd=cwd, env=dict(env), stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
        stderr=subprocess.PIPE, start_new_session=True,
    )
    exit_code: Optional[int]
    try:
        out, err = process.communicate(timeout=timeout)
        exit_code = process.returncode
    except subprocess.TimeoutExpired:
        _kill_group(process.pid)
        out, err = process.communicate()
        exit_code = None
    finally:
        _kill_group(process.pid)
    return Completed(
        exit_code, out.decode("utf-8", errors="replace"), err.decode("utf-8", errors="replace"),
        time.monotonic() - started,
    )


def _kill_group(pid: int) -> None:
    try:
        os.killpg(pid, signal.SIGKILL)
    except (ProcessLookupError, PermissionError):
        # The group has already exited.
        return
