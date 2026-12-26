import asyncio
from typing import Any

import click
from client.llm_client import LLMClient


class CLI:
    def __init__(self):
        pass

    def run_single(self):
        pass

async def run(messages: dict[str, Any]):
    print("Run started")

    client = LLMClient()
    print("Client initialized")

    async for event in client.chat_completion(messages, True):
        print("Received event:", event)

    print("Stream completed")


@click.command()
@click.argument("prompt",required=False)
def main(
    prompt:str|None
):
  
    messages = [
        {
            'role': 'user',
            'content': prompt 
        }
    ]
    asyncio.run(run(messages))

    print("done")


if __name__ == "__main__":
    main()

