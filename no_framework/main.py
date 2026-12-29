from prompts import system_prompt
from agent import run_agent


def chat():
    messages = [{'role': 'system', 'content': system_prompt}]
    while True:
        my_input = input()
        if my_input.strip().lower() == 'exit':
            break
    
        user_message = {'role': 'user', 'content': my_input}
        messages.append(user_message)

        response = run_agent(messages)
        print(response)



if __name__ == '__main__':
    chat()