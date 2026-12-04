from app.services.anthropic_service import AnthropicService


class OCRService:

    def __init__(self):
        self.anthropic_service = AnthropicService()

    async def extract_bill(
        self,
        image_path: str,
    ) -> dict:

        extracted_data = await self.anthropic_service.extract_bill(
            image_path
        )

        return extracted_data