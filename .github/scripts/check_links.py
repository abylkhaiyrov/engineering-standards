"""Fail when a relative Markdown link points at a missing file."""
import re
import subprocess
import sys
from pathlib import Path

LINK = re.compile(r"\]\(<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\)")


def broken_links(root: Path, names):
    for name in names:
        source = root / name
        for target in LINK.findall(source.read_text(encoding="utf-8")):
            if re.match(r"[a-z][a-z0-9+.-]*:|#", target, re.IGNORECASE):
                continue
            if not (source.parent / target.split("#")[0]).exists():
                yield f"{name}: {target}"


if __name__ == "__main__":
    repo = Path(__file__).resolve().parents[2]
    listed = subprocess.run(
        ["git", "-C", str(repo), "ls-files", "--cached", "--others", "--exclude-standard", "*.md"],
        capture_output=True, text=True, check=True,
    ).stdout.splitlines()
    # Saved agent output is data, not documentation.
    names = [n for n in listed if not n.startswith("benchmarks/results/") or n.endswith("report.md")]
    problems = list(broken_links(repo, names))
    print("\n".join(problems) or f"{len(names)} files, no broken links")
    sys.exit(1 if problems else 0)
