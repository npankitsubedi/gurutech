from openai import AsyncOpenAI
from app.config import settings
from app.context import SYSTEM_PROMPT

_client: AsyncOpenAI | None = None


def _get_client() -> AsyncOpenAI:
    global _client
    if _client is None:
        _client = AsyncOpenAI(api_key=settings.openai_api_key)
    return _client


async def generate_response(user_message: str, history: list[dict]) -> str | None:
    """Generate AI response about Guru Technology services.

    Returns None on any error for the caller to handle with a fallback message.
    """
    try:
        messages = [
            {"role": "system", "content": SYSTEM_PROMPT},
            *history[-10:],  # Keep last 10 messages for context
            {"role": "user", "content": user_message},
        ]

        client = _get_client()
        response = await client.chat.completions.create(
            model=settings.model_name,
            messages=messages,
            max_tokens=500,
            temperature=0.7,
        )
        return response.choices[0].message.content
    except Exception:
        return None
