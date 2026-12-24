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

    await client.chat_completion(messages, False)
    print("done")


if __name__ == '__main__':
    asyncio.run(main())