import sys
import tempfile
import unittest
from pathlib import Path

import support  # noqa: F401

from bench import process, sandbox


@unittest.skipUnless(sandbox.available(), "needs macOS sandbox-exec")
class GradingSandboxTest(unittest.TestCase):
    def test_confines_agent_code(self):
        with tempfile.TemporaryDirectory() as inside, tempfile.TemporaryDirectory() as outside:
            inside, outside = Path(inside).resolve(), Path(outside).resolve()
            (outside / "answer").write_text("42")
            probe = (
                "import socket, sys, pathlib\n"
                "def attempt(label, action):\n"
                "    try:\n        action(); print(label, 'allowed')\n"
                "    except OSError:\n        print(label, 'denied')\n"
                f"attempt('read', lambda: pathlib.Path({str(outside / 'answer')!r}).read_text())\n"
                f"attempt('write', lambda: pathlib.Path({str(outside / 'new')!r}).write_text('x'))\n"
                "attempt('network', lambda: socket.create_connection(('1.1.1.1', 443), timeout=3))\n"
                "attempt('own', lambda: pathlib.Path('mine').write_text('x'))\n"
            )
            command = sandbox.wrap([sys.executable, "-I", "-c", probe], inside, [sys.base_prefix])
            result = process.run(command, inside, {}, 30)
        self.assertEqual(
            result.stdout.split("\n")[:4],
            ["read denied", "write denied", "network denied", "own allowed"],
            result.stderr,
        )

    def test_loopback_only_on_request(self):
        probe = (
            "import socket\n"
            "def attempt(label, action):\n"
            "    try:\n        action(); print(label, 'allowed')\n"
            "    except OSError:\n        print(label, 'denied')\n"
            "def serve():\n"
            "    server = socket.create_server(('127.0.0.1', 0))\n"
            "    socket.create_connection(server.getsockname(), timeout=3)\n"
            "attempt('loopback', serve)\n"
            "attempt('network', lambda: socket.create_connection(('1.1.1.1', 443), timeout=3))\n"
        )
        with tempfile.TemporaryDirectory() as inside:
            inside = Path(inside).resolve()
            for loopback, expected in ((False, "denied"), (True, "allowed")):
                command = sandbox.wrap([sys.executable, "-I", "-c", probe], inside, [sys.base_prefix], loopback)
                result = process.run(command, inside, {}, 30)
                self.assertEqual(
                    result.stdout.split("\n")[:2], [f"loopback {expected}", "network denied"], result.stderr)


if __name__ == "__main__":
    unittest.main()
