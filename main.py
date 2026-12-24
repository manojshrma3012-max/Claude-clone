import asyncio

from client.llm_client import LLMClient


async def main():
    client = LLMClient()
    messages = [
        {
            'role': 'user',
            'content': 'hey how are you'
        }
    ]

    async for event in client.chat_completion(messages, False):
        print(event)

    print("done")


if __name__ == '__main__':
    asyncio.run(main())