from openai import OpenAI
import json
from config import API_KEY, BASE_URL, MAX_ITERATIONS, MODEL_NAME
from tools import my_tools
from schemas import tools

llm = OpenAI(api_key=API_KEY, base_url=BASE_URL)


def execute_tool(tool_call):
    tool_call_id = tool_call.id
    tool_call_name = tool_call.function.name

    try:
        tool_call_args = json.loads(tool_call.function.arguments)
        func = my_tools[tool_call_name]
        run_func = func(**tool_call_args)
    except Exception as e:
        run_func = f'Error: {e}'

    return {'role': 'tool', 'content': run_func, 'tool_call_id': tool_call_id}



def run_agent(messages):
    for _ in range(MAX_ITERATIONS):
        response = llm.chat.completions.create(model=MODEL_NAME, messages=messages, tools=tools)
        
        if response.choices[0].finish_reason == 'tool_calls':
            messages.append(response.choices[0].message)
    
            tool_calls = response.choices[0].message.tool_calls
            for tool_call in tool_calls:
                messages.append(execute_tool(tool_call))
    
        
        elif response.choices[0].finish_reason == 'stop':
            content = response.choices[0].message.content
            messages.append({'role': 'assistant', 'content': content})
            return content
            
        else:
            return 'error'

    else:
        return 'there is a problem:)'