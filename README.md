# Mini JARVIS

Mini JARVIS is a Persian-speaking terminal assistant built with Python. It can tell you the local time, list files and folders, and create folders inside a dedicated JARVIS folder.

The current version lives in `no_framework/`. I built it to learn how an AI agent chooses tools and uses their results without an agent framework. I plan to build a second version with a framework for comparison.

## Try a conversation

Enter these messages one at a time in the same chat.

> اسم من علی هست.
>
> یک پوشه به اسم من بساز.
>
> حالا چه پوشه‌هایی دارم؟

The assistant can use the name from your first message to create a folder called `علی`. It keeps the chat history until you exit.

## Run locally

You need Python 3.12 or later, [uv](https://docs.astral.sh/uv/), and an AvalAI API key with access to the model in `no_framework/config.py`.

Open PowerShell in the project root. Run these commands once to install dependencies, create the working folder, and copy the settings template if needed.

```powershell
uv sync
New-Item -ItemType Directory -Force -Path "$HOME\Desktop\JARVIS folder"
if (!(Test-Path no_framework/.env)) {
    Copy-Item no_framework/.env.example no_framework/.env
}
```

Open `no_framework/.env` and set `AVALAI_API_KEY` and `AVALAI_BASE_URL` using your provider's settings. Keep this file out of Git.

If your Desktop is in a different location, update `JARVIS_PATH` in `no_framework/config.py` to point to the folder you created.

Start the chat from the project root.

```powershell
uv run no_framework/main.py
```

Type `exit` to end the session.

## How it works

1. `main.py` adds your message to the chat history.
2. `agent.py` sends the history and tool descriptions to the model using the OpenAI Python SDK.
3. If the model requests tools, Python runs them in order and sends each result back with its request ID.
4. The loop ends when the model answers or reaches five model requests for that user message.

The tool descriptions are in `schemas.py`, the Python functions are in `tools.py`, and the assistant's instructions are in `prompts.py`.

**Privacy:** The API receives your messages and tool results, including file and folder names when you ask for a listing. The listing tool does not read file contents. Use a dedicated folder with names you are comfortable sharing.
