# Mini JARVIS

Mini JARVIS is a Persian-speaking terminal assistant built with Python. It can tell you the local time, list files and folders, and create folders inside a dedicated JARVIS folder.

I built the same assistant three ways to learn how AI agents use tools and remember conversations.

## Implementations

| Version | Description |
|---|---|
| `no_framework/` | Uses the OpenAI Python SDK and a Python loop I wrote to handle tool calls. |
| `with_openai_agents_sdk/` | Uses the OpenAI Agents SDK to run the agent loop and tools. |
| `with_langchain/` | Uses LangChain to run the agent and LangGraph to save chat history in memory. |

## Features

All three versions support the same features.

- Conversations in Persian
- Function calling, including multiple tool calls in one request
- Chat history during the current session
- Error handling and a limit on how long the agent loop can run
- File and folder operations inside a dedicated working folder

## Available Tools

| Tool | Description |
|---|---|
| `get_current_time` | Returns the local time on the computer running Mini JARVIS. |
| `list_files` | Lists files and folders directly inside the JARVIS folder. |
| `create_folder` | Creates a new folder inside the JARVIS folder. |

## Try a Conversation

Enter these messages one at a time in the same chat.

> اسم من علی هست.
>
> یک پوشه به اسم من بساز.
>
> حالا چه پوشه‌هایی دارم؟

The assistant can use the name from your first message to create a folder called `علی`. The last message asks it to list your folders.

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
├── with_langchain/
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

Open PowerShell in the project root and run the following command.

```powershell
uv sync
```

### 2. Create the working folder

```powershell
New-Item -ItemType Directory -Force -Path "$HOME\Desktop\JARVIS folder"
```

If your Desktop is in a different location, update `JARVIS_PATH` in `config.py` for each version you want to run.

### 3. Configure environment variables

These commands create a local `.env` file for each version and keep any existing settings.

```powershell
if (!(Test-Path no_framework/.env)) {
    Copy-Item no_framework/.env.example no_framework/.env
}

if (!(Test-Path with_openai_agents_sdk/.env)) {
    Copy-Item with_openai_agents_sdk/.env.example with_openai_agents_sdk/.env
}

if (!(Test-Path with_langchain/.env)) {
    Copy-Item with_langchain/.env.example with_langchain/.env
}
```

Open the `.env` file for the version you want to run and enter your provider settings.

```env
AVALAI_API_KEY=your_api_key
AVALAI_BASE_URL=your_base_url
```

Keep your `.env` files out of Git.

### 4. Start the assistant

Choose one version.

**Without an agent framework**

```powershell
uv run no_framework/main.py
```

**With the OpenAI Agents SDK**

```powershell
uv run with_openai_agents_sdk/main.py
```

**With LangChain**

```powershell
uv run with_langchain/main.py
```

Type `exit` to end the session. Chat history is cleared when the program closes.

## Implementation Comparison

| Component | Without a Framework | OpenAI Agents SDK | LangChain |
|---|---|---|---|
| Agent loop | Python loop | `Runner.run()` | `memory_agent.invoke()` |
| Tool definitions | Manual JSON schemas | `@function_tool` | `@tool` |
| Tool execution | Python code | Managed by the SDK | Managed by LangChain |
| Chat history | Manual message list | `response.to_input_list()` | `InMemorySaver` and `thread_id` |
| Limit per request | 5 model calls | `max_turns=5` | `recursion_limit=10` |
| Instructions | System message | `instructions` | `system_prompt` |

The first two versions count model calls. LangChain counts graph steps. Calling the model and running tools can take separate steps, so a limit of 10 steps does not mean 10 model calls.

## How It Works

### Without a Framework

1. The program adds your message to the chat history.
2. It sends the history and tool descriptions from `schemas.py` to the model.
3. The model answers or requests one or more tools.
4. Python runs the requested tools and sends the results back to the model.
5. The loop continues until the model answers or reaches the limit.

### With the OpenAI Agents SDK

1. The program sends the chat history and your new message to `Runner.run()`.
2. The model decides which tools to use.
3. The SDK runs the requested tools and sends their results back to the model.
4. The runner returns the final response.
5. The program saves the updated history using `response.to_input_list()`.

### With LangChain

1. The program sends only your new message and the run settings to `memory_agent.invoke()`.
2. The agent uses `thread_id` to load the conversation from `InMemorySaver`.
3. If the model requests tools, LangChain runs them and sends the results back to the model.
4. LangGraph saves the updated conversation in memory for the next request.
5. The program prints the text of the last message using `response["messages"][-1].text`.

## Learning Goals

- Build an agent loop from scratch.
- Understand how a model chooses tools and uses their results.
- Compare manual tool schemas with schemas generated from Python functions.
- Explore three ways to manage chat history.
- See which parts of the agent loop each framework handles.

## Privacy

The model provider receives your messages and tool results. When you ask for a listing, the results include file and folder names.

The listing tool does not read file contents. Use a dedicated working folder with names you are comfortable sharing.
