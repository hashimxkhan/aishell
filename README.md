# ai-shell

`ai-shell` is a lightweight CLI wrapper around `bash` that adds one capability:
it can translate natural language requests into shell commands using a local Ollama model, then execute them.

This is an MVP implementation focused on simplicity and reliability.

## Features

- Interactive REPL prompt: `ai-shell >`
- Pass-through execution for normal shell commands
- Natural language to bash translation via Ollama (`qwen2.5-coder:7b`)
- Command execution through real `bash`
- Command history and arrow-key navigation via `readline`
- Basic context injection (current directory + file list)
- Confirmation prompt before executing any AI-generated command
- Stronger warning prompt for risky commands (for example `rm` and `mv`)

## Project Structure

- `aishell.py` - main REPL loop
- `llm.py` - Ollama API integration and translation prompt
- `executor.py` - command execution through `bash`
- `utils.py` - command detection and environment context
- `README.md` - setup and usage docs

## Requirements

- Python 3.8+
- [Ollama](https://ollama.com/) installed
- `llama3` model pulled locally

## Install Ollama

Follow the install steps for your OS from:

- [https://ollama.com/download](https://ollama.com/download)

Start Ollama (if not auto-started by your install):

```bash
ollama serve
```

## Pull the model

```bash
ollama pull qwen2.5-coder:7b
```

## Run ai-shell

From the project directory:

```bash
python aishell.py
```

You should see:

```text
ai-shell >
```

## Example Usage

```text
ai-shell > ls
README.md
aishell.py
executor.py
llm.py
utils.py

ai-shell > find python files larger than 10mb
AI -> find . -name "*.py" -size +10M
./app.py
./utils.py
```

## Notes

- Normal commands are executed directly.
- If the first token is not found in `PATH` (or known shell builtins), input is treated as natural language.
- `cd` is handled in-process so directory changes persist across REPL commands.
- The MVP uses `shell=True` intentionally to preserve shell behavior.
