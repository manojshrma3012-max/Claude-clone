from openai import AsyncOpenAI
import os 
import dotenv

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
