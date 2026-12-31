from agent import memory_agent, config
from langgraph.errors import GraphRecursionError


def main():
    while True:
        my_input = input()
        if my_input.strip().lower() == 'exit':
            break

        user_message = {'messages': [{'role': 'user', 'content': my_input}]}

        try:
            response = memory_agent.invoke(user_message, config=config)
            
            print(response['messages'][-1].text)
        

        except GraphRecursionError:
            print('تعداد مراحل اجرای درخواست بیش از حد مجاز شد.')

        except Exception as e:
            print(f'خطایی رخ داد: {e}')


if __name__ == '__main__':
    main()