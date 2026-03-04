"""Utility helpers for ai-shell."""

from __future__ import annotations

import os
import shutil
from typing import Dict


def is_valid_command(user_input: str) -> bool:
    """Return True if input appears to be a direct shell command.

    Strategy:
    - Empty input is not a command.
    - If first token resolves in PATH, treat as command.
    - Shell builtins such as `cd` are also valid commands.
    """
    text = user_input.strip()
    if not text:
        return False

    first_word = text.split()[0]
    shell_builtins = {"cd", "exit", "pwd", "echo", "export", "alias", "unalias", "history"}

    return shutil.which(first_word) is not None or first_word in shell_builtins


def get_environment_context(max_files: int = 50) -> Dict[str, str]:
    """Return minimal local context for better command generation."""
    cwd = os.getcwd()
    try:
        entries = sorted(os.listdir(cwd))[:max_files]
    except OSError:
        entries = []

    files_text = ", ".join(entries) if entries else "(no visible files)"
    return {
        "cwd": cwd,
        "files": files_text,
    }


def is_potentially_dangerous_command(command: str) -> bool:
    """Return True for commands that can modify/delete/move data."""
    text = command.strip()
    if not text:
        return False

    first_word = text.split()[0]
    dangerous_commands = {
        "rm",
        "mv",
        "cp",
        "chmod",
        "chown",
        "dd",
        "mkfs",
        "shutdown",
        "reboot",
        "kill",
        "pkill",
        "truncate",
        "ln",
    }
    return first_word in dangerous_commands
