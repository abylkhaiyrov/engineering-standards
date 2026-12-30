"""Fetch a case workspace from a pinned commit, without any history."""
from __future__ import annotations

import io
import os
import shutil
import subprocess
import tarfile
import tempfile
from pathlib import Path

from .cases import Case, CaseError

FETCH_TIMEOUT = 300


def fetch(case: Case) -> None:
    """Export the tree of the pinned commit. Later commits never reach the workspace."""
    if not case.source or case.workspace.is_dir():
        return
    commit = case.source["commit"]
    with tempfile.TemporaryDirectory(prefix="s-") as temporary:
        clone = Path(temporary) / "clone"
        tree = Path(temporary) / "tree"
        for command in (["git", "clone", "--quiet", "--no-checkout", case.source["git"], str(clone)],
                        ["git", "-C", str(clone), "archive", "--format=tar", commit]):
            try:
                # Never wait for a password prompt: a source case must be publicly readable.
                result = subprocess.run(command, capture_output=True, timeout=FETCH_TIMEOUT,
                                        stdin=subprocess.DEVNULL, env={**os.environ, "GIT_TERMINAL_PROMPT": "0"})
            except subprocess.TimeoutExpired as error:
                raise CaseError(f"{case.id}: cannot fetch the source: no answer in {FETCH_TIMEOUT}s") from error
            if result.returncode != 0:
                raise CaseError(f"{case.id}: cannot fetch the source: {result.stderr.decode(errors='replace')[:300]}")
        tree.mkdir()
        with tarfile.open(fileobj=io.BytesIO(result.stdout)) as archive:
            for member in archive:
                parts = Path(member.name).parts
                # Links and paths that leave the tree are skipped: the content is not ours.
                if not member.isfile() or member.name.startswith("/") or ".." in parts:
                    continue
                target = tree.joinpath(*parts)
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(archive.extractfile(member).read())
        case.workspace.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(tree), str(case.workspace))
