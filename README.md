# Mini JARVIS

Mini JARVIS is a Persian-speaking terminal assistant built with Python. It can tell you the local time, list files and folders, and create folders inside a dedicated JARVIS folder.

I built this project to learn how AI agents work and compare two ways of building the same assistant.

## Implementations

This project includes two implementations with the same features.

| Version | Description |
|---|---|
| `no_framework/` | Built with the OpenAI Python SDK and a manually implemented agent loop. |
| `with_openai_agents_sdk/` | Built with the OpenAI Agents SDK, which handles the agent loop and tool execution. |

Both versions use the same three tools, support Persian conversations, and keep chat history during the session.

## Features

- Persian language support
- Function calling
- Multiple tool calls in a single request
- In-memory conversation history
- Error handling
- A maximum of five model calls per user request
- File and folder operations limited to a dedicated working folder

## Available Tools

| Tool | Description |
|---|---|
| `get_current_time` | Returns the current local time. |
| `list_files` | Lists files and folders inside the JARVIS folder. |
| `create_folder` | Creates a new folder inside the JARVIS folder. |

## Try a Conversation

Enter these messages one at a time in the same chat.

> اسم من علی هست.
>
> یک پوشه به اسم من بساز.
>
> حالا چه پوشه‌هایی دارم؟

The assistant can use the name from your first message to create a folder called `علی`. It keeps the chat history until you exit.

## Project Structure

```text
mini-jarvis/
├── no_framework/
│   ├── .env.example
│   ├── agent.py
│   ├── config.py
│   ├── main.py
│   ├── prompts.py
│   ├── schemas.py
│   └── tools.py
├── with_openai_agents_sdk/
│   ├── .env.example
│   ├── agent.py
│   ├── config.py
│   ├── main.py
│   ├── prompts.py
│   └── tools.py
├── .gitignore
├── README.md
├── pyproject.toml
└── uv.lock
```

## Requirements

- Python 3.12 or later
- [uv](https://docs.astral.sh/uv/)
- An AvalAI API key with access to the configured model

## Run Locally

### 1. Install dependencies

Open PowerShell in the project root and run:

```powershell
uv sync
```

### 2. Create the working folder

```powershell
New-Item -ItemType Directory -Force -Path "$HOME\Desktop\JARVIS folder"
```

If your Desktop is in a different location, update `JARVIS_PATH` in the `config.py` file of each version you want to run.

### 3. Configure environment variables

Copy the environment template for each version if needed.

```powershell
if (!(Test-Path no_framework/.env)) {
    Copy-Item no_framework/.env.example no_framework/.env
}

if (!(Test-Path with_openai_agents_sdk/.env)) {
    Copy-Item with_openai_agents_sdk/.env.example with_openai_agents_sdk/.env
}
```

Open the `.env` files and enter your provider settings.

```env
AVALAI_API_KEY=your_api_key
AVALAI_BASE_URL=your_base_url
```

Keep your `.env` files out of Git.

### 4. Start the assistant

**Without an agent framework**

```powershell
uv run no_framework/main.py
```

**With the OpenAI Agents SDK**

```powershell
uv run with_openai_agents_sdk/main.py
```

Type `exit` to end the session.

## Implementation Comparison

| Component | Without Framework | OpenAI Agents SDK |
|---|---|---|
| Agent loop | Manual Python loop | `Runner.run()` |
| Tool definitions | Manual JSON schemas | `@function_tool` |
| Tool execution | Manual execution | Managed by the SDK |
| Conversation history | Manual message management | `response.to_input_list()` |
| Maximum turns | Manual loop limit | `max_turns=5` |
| Agent instructions | System prompt | Agent instructions |

## How It Works

### Without a Framework

1. The program adds the user's message to the chat history.
2. It sends the history and tool descriptions to the model.
3. The model decides whether to answer or request a tool.
4. Python runs the requested tools and sends the results back to the model.
5. The loop continues until the model answers or reaches the configured limit.

Tool schemas are defined manually in `schemas.py`.

### With the OpenAI Agents SDK

1. The program sends the conversation history and the new message to `Runner.run()`.
2. The agent decides which tools to use.
3. The SDK runs the requested tools and sends their results back to the model.
4. The runner returns the final response.
5. The program updates the conversation history using `response.to_input_list()`.

Tool schemas are generated automatically from Python functions using the `@function_tool` decorator.

## Learning Goals

- Understand how AI agents make decisions.
- Learn how function calling works.
- Implement an agent loop from scratch.
- Manage conversation history.
- Understand how agent frameworks simplify tool execution.
- Compare manual and framework-based implementations.

## Privacy

The model provider receives your messages and tool results, including file and folder names when you request a listing.

The listing tool does not read file contents. Use a dedicated working folder with names you are comfortable sharing.