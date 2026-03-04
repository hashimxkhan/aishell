"""Ollama integration for natural-language to bash translation."""

from __future__ import annotations

import json
from typing import Dict
from urllib import error, request

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3"


def clean_command(cmd: str) -> str:
    cmd = cmd.strip()

    cmd = cmd.replace("```bash", "")
    cmd = cmd.replace("```", "")
    cmd = cmd.replace("`", "")

    cmd = cmd.split("\n")[0]

    return cmd.strip()


def _build_prompt(user_text: str, context: Dict[str, str]) -> str:
    return (
        "You are an expert Linux shell user.\n\n"
        "Convert the user's request into a single bash command.\n\n"
        "Rules:\n"
        "- output ONLY the command\n"
        "- no explanation\n"
        "- no markdown\n"
        "- prefer POSIX compatible commands\n\n"
        "- NO ` ` to start or end your command\n\n"
        f"Current directory: {context.get('cwd', '')}\n"
        f"Files: {context.get('files', '')}\n\n"
        f"User request: {user_text}\n"
    )


def translate_to_bash(text: str, context: Dict[str, str]) -> str:
    """Translate natural language text into a bash command via Ollama."""
    prompt = _build_prompt(text, context)

    payload = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False,
    }

    req = request.Request(
        OLLAMA_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    try:
        with request.urlopen(req, timeout=60) as resp:
            raw = resp.read().decode("utf-8")
    except error.URLError as exc:
        raise RuntimeError(
            "Could not reach Ollama at http://localhost:11434. "
            "Ensure Ollama is running."
        ) from exc

    try:
        data = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise RuntimeError("Invalid JSON response from Ollama.") from exc

    result = data.get("response", "").strip()
    if not result:
        raise RuntimeError("Ollama returned an empty command.")

    return clean_command(result)
