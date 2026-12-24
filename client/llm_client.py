from openai import AsyncOpenAI
import os 
import dotenv
from typing import Any

dotenv.load_dotenv()

class LLMClient:
    def __init__(self) ->None:
        self._client = AsyncOpenAI | None


    def get_client(self) -> AsyncOpenAI:
        if self._client is None:
            api_key = os.getenv("OPENROUTER_API_KEY")
            if not api_key:
                raise ValueError("MISTRAL_API_KEY is not set in the environment variables.")
            self._client = AsyncOpenAI(
                         api_key=api_key,
                         base_url="https://openrouter.ai/api/v1")
        return self._client

    async def close_client(self):
        if self._client:
            await self._client.aclose()
            self._client = None    

    async def chat_completeion(self,messages:list[dict:Any],stream:bool=True):
        client = self.get_client()
        kwargs = {
            "model":"z-ai/glm-5.3:free",
            "messages":messages,
            "stream":stream
        }
        if stream:
            self._stream_response(client,kwargs)
        else:
            self.non_stream_response(client,kwargs)    

    async def _stream_response(self):
        pass
    async def non_stream_response(self,clinet:AsyncOpenAI,kwargs:dict[str,Any]):
       response = await clinet.chat.completions.create(**kwargs)
       print(response) 
              


