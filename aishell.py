"""Main REPL entrypoint for ai-shell."""

from __future__ import annotations

import readline  # noqa: F401  # Enables history and arrow keys in interactive mode.

from executor import run_command
from llm import translate_to_bash
from utils import (
    get_environment_context,
    is_potentially_dangerous_command,
    is_valid_command,
)

PROMPT = "ai-shell > "


def main() -> None:
    while True:
        try:
            user_input = input(PROMPT)
        except KeyboardInterrupt:
            print("\nUse 'exit' or 'quit' to leave ai-shell.")
            continue
        except EOFError:
            print()
            break

        text = user_input.strip()
        if not text:
            continue

        if text.lower() in {"exit", "quit"}:
            break

        if is_valid_command(text):
            run_command(text)
            continue

        try:
            context = get_environment_context()
            generated = translate_to_bash(text, context)
            print(f"AI -> {generated}")

            if is_potentially_dangerous_command(generated):
                answer = input("Potentially dangerous command. Execute? [y/N]: ").strip().lower()
            else:
                answer = input("Execute AI command? [y/N]: ").strip().lower()

            if answer in {"y", "yes"}:
                run_command(generated)
            else:
                print("Skipped.")
        except Exception as exc:  # Keep loop alive for MVP reliability.
            print(f"Error: {exc}")


if __name__ == "__main__":
    main()
