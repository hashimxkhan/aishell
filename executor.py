"""Command execution helpers for ai-shell."""

from __future__ import annotations

import os
import subprocess


def run_command(command: str) -> int:
    """Execute a command through bash and stream output to terminal.

    Special-case `cd` to preserve process working directory for REPL session.
    """
    text = command.strip()
    if not text:
        return 0

    if text.startswith("cd"):
        parts = text.split(maxsplit=1)
        target = os.path.expanduser(parts[1]) if len(parts) > 1 else os.path.expanduser("~")
        try:
            os.chdir(target)
            return 0
        except OSError as exc:
            print(f"cd: {exc}")
            return 1

    completed = subprocess.run(text, shell=True, executable="/bin/bash")
    return completed.returncode
