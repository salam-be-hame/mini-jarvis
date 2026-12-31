from langchain_openai import ChatOpenAI
from config import MODEL_NAME, BASE_URL, API_KEY
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver
from tools import tools
from prompts import system_prompt


llm = ChatOpenAI(model=MODEL_NAME, base_url=BASE_URL, api_key=API_KEY, temperature=0)

memory = InMemorySaver()
config = {'configurable': {'thread_id': '1'}, 'recursion_limit': 10}

memory_agent = create_agent(model=llm, tools=tools, system_prompt=system_prompt, checkpointer=memory)