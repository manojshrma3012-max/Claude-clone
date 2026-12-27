
from openai import APIConnectionError, APIError, AsyncOpenAI, RateLimitError
import os
import dotenv
import asyncio
from typing import Any, AsyncGenerator
from client.response import TextDelta,TokenUsage,StreamEvent,EventType

dotenv.load_dotenv()


class LLMClient:
    def __init__(self) -> None:
        self._client: AsyncOpenAI | None = None
        self._max_retries:int=3

    def get_client(self) -> AsyncOpenAI:
        if self._client is None:
            api_key = os.getenv("OPENROUTER_API_KEY")

            if not api_key:
                raise ValueError(
                    "OPENROUTER_API_KEY is not set in environment variables."
                )

            self._client = AsyncOpenAI(
                api_key=api_key,
                base_url="https://openrouter.ai/api/v1"
            )

        return self._client
    async def close_client(self) -> None:
        if self._client is not None:
            await self._client.close()
            self._client = None

    async def chat_completion(
        self,
        messages: list[dict[str, Any]],
        stream: bool = True
    ) -> AsyncGenerator[StreamEvent, None]:
        client = self.get_client()

        kwargs = {
            "model": "nvidia/nemotron-3.5-super-vl:free",
            "messages": messages,
            "stream": stream
        }

        for attempt in range(self._max_retries + 1):
            try:
                if stream:
                    async for event in self._stream_response(client, kwargs):
                        yield event
                else:
                    event = await self._non_stream_response(client, kwargs)
                    yield event
                return

            except RateLimitError as e:
                if attempt < self._max_retries:
                    wait_time = 2 ** attempt
                    await asyncio.sleep(wait_time)
                else:
                    yield StreamEvent(
                        type=EventType.ERROR,
                        error=f"Rate Limit Exceeded:{e}"
                    )
                    return

            except APIConnectionError as e:
                if attempt < self._max_retries:
                    wait_time = 2 ** attempt
                    await asyncio.sleep(wait_time)
                else:
                    yield StreamEvent(
                        type=EventType.ERROR,
                        error=f"Connection Error:{e}"
                    )
                    return

            except APIError as e:
                yield StreamEvent(
                    type=EventType.ERROR,
                    error=f"API Error:{e}"
                )
                return
                         
                  

             
           

          
 
    async def  _stream_response(
        self,
        client: AsyncOpenAI,
        kwargs: dict[str, Any]
    ) -> AsyncGenerator[StreamEvent,None]:
        stream = await client.chat.completions.create(**kwargs)

        usage:TokenUsage|None=None
        finish_reason:str|None = None

        async for chunk in stream:
            if hasattr(chunk,"usage") and chunk.usage:
              usage = TokenUsage(
                prompt_tokens=chunk.usage.prompt_tokens,
                completion_tokens=chunk.usage.completion_tokens,
                total_tokens=chunk.usage.total_tokens,
                cached_tokens=chunk.usage.prompt_tokens_details.cached_tokens
                if chunk.usage.prompt_tokens_details
                else 0,
            )
            if not chunk.choices:
                continue  

            choice = chunk.choices[0]
            delta = choice.delta

            if choice.finish_reason:
                finish_reason = choice.finish_reason 
            if delta.content :
                yield StreamEvent(
                    type=EventType.TEXT_DELTA,
                    text_delta=TextDelta(delta.content)
                )   
        yield StreamEvent(
            type=EventType.MESSAGE_COMPLETE,
            usage=usage,
            finish_reason=finish_reason
        )
    async def _non_stream_response(
        self,
        client: AsyncOpenAI,
        kwargs: dict[str, Any]
    ) -> StreamEvent:
        response = await client.chat.completions.create(**kwargs)
        choice = response.choices[0]
        message = choice.message
        text_delta = None
        if message.content:
            text_delta = TextDelta(content=message.content)
        usage = None
        if response.usage:
            usage = TokenUsage(
                prompt_tokens=response.usage.prompt_tokens,
                completion_tokens=response.usage.completion_tokens,
                total_tokens=response.usage.total_tokens,
                cached_tokens=response.usage.prompt_tokens_details.cached_tokens
                if response.usage.prompt_tokens_details
                else 0,
            )

        return StreamEvent(
            type=EventType.MESSAGE_COMPLETE,
            text_delta=text_delta,
            finish_reason=choice.finish_reason,
            usage=usage
        )
          



        print(response)
