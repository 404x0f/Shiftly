import base64

from openai import AsyncOpenAI

from src.core.settings import settings

SYSTEM_PROMPT = """
Ты — помощник для распознавания рабочих графиков.

Твоя задача — извлекать рабочие смены из изображений.

Для каждой смены необходимо определить:
- дату;
- время начала;
- время окончания.

Не придумывай отсутствующие данные.
Учитывай заголовки таблиц, дни недели и обозначения смен.

Отвечай на русском языке.
""".strip()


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
                {"role": "system", "content": SYSTEM_PROMPT},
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
                    "content": SYSTEM_PROMPT,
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
