import asyncio
from agent import agent
from agents import Runner
from agents.exceptions import MaxTurnsExceeded

async def main():
    messages = []
    while True:
        my_input = input()
        if my_input.strip().lower() == 'exit':
            break

        user_message = {'role': 'user', 'content': my_input}

        try:
            response = await Runner.run(agent, messages + [user_message], max_turns=5)
            print(response.final_output)
        
            messages = response.to_input_list()

        except MaxTurnsExceeded:
            print('تعداد مراحل اجرای درخواست بیش از حد مجاز شد.')

        except Exception as e:
            print(f'خطایی رخ داد: {e}')


if __name__ == '__main__':
    asyncio.run(main())




