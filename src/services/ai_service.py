import base64

from openai import AsyncOpenAI

from src.core.settings import settings
from src.services.prompt import SYSTEM_PROMPT


class AIService:
    def __init__(self):
        self.client = AsyncOpenAI(
            api_key=settings.openai_api_key,
            base_url=settings.openai_base_url,
        )

    async def generate_reply(self, user_message: str) -> str:
        response = await self.client.chat.completions.create(
            model="deepseek-flash",
            messages=[
                {"role": "system", "content": 'TEST'},  # TODO: заменить 'Test'
                {
                    "role": "user",
                    "content": user_message,
                },
            ],
        )

        return response.choices[0].message.content or ""

    async def recognize_schedule(
        self,
        image_bytes: bytes,
        staff_name: str,
        current_month: int | None = None,
        content_type: str = "image/jpeg",
    ) -> str:
        image_base64 = base64.b64encode(
            image_bytes
        ).decode("utf-8")

        response = await self.client.chat.completions.create(
            model="deepseek-flash",
            messages=[
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT.format(staff_name=staff_name, current_month=current_month),
                },
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text",
                            "text": (
                                "Распознай все рабочие смены "
                                "на этом изображении."
                            ),
                        },
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": (
                                    f"data:{content_type};"
                                    f"base64,{image_base64}"
                                ),
                                "detail": "original",
                            },
                        },
                    ],
                },
            ],
        )

        return response.choices[0].message.content or ""


ai_service = AIService()
