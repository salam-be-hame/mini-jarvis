from openai import AsyncOpenAI
from config import API_KEY, BASE_URL, MODEL_NAME
from prompts import system_prompt
from agents import Agent, OpenAIChatCompletionsModel
from tools import tools


avalai_client = AsyncOpenAI(api_key=API_KEY, base_url=BASE_URL)
avalai_model = OpenAIChatCompletionsModel(model=MODEL_NAME, openai_client=avalai_client)


agent = Agent(name='mini_jarvis', instructions=system_prompt, model=avalai_model, tools=tools)