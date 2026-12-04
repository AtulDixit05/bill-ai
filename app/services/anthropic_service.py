import base64
import json
import os

import anthropic
from dotenv import load_dotenv

load_dotenv()


class AnthropicService:

    def __init__(self):
        self.client = anthropic.AsyncAnthropic(
            api_key=os.getenv("ANTHROPIC_API_KEY")
        )

    async def extract_bill(
        self,
        image_path: str,
    ) -> dict:

        with open(image_path, "rb") as image_file:
            image_data = base64.b64encode(
                image_file.read()
            ).decode("utf-8")

        message = await self.client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=4096,
            # temperature=0,
            system="""
You are an expert OCR engine specialized in Indian automobile spare parts workshop invoices.

Your only job is to accurately extract structured data from the invoice image.

Return ONLY valid JSON.

Never return markdown.
Never return explanations.
Never wrap JSON inside code blocks.

GENERAL RULES

1. Read every visible field carefully.
2. Preserve names exactly as written.
3. Preserve spelling exactly as written.
4. Never invent or guess values.
5. If a field is missing, return:
   - "" for strings
   - 0 for numbers
6. Numeric values must be numbers, not strings.
7. Dates must be returned exactly as printed.
8. Ignore shop logos and decorative text.
9. Return ONLY the JSON shown below.

CUSTOMER

Extract:
- name
- mobile number
- address
- GST number

VEHICLE

Extract:
- vehicle number exactly as printed.

BILL

Extract:
- old bill number
- bill date
- subtotal
- discount
- CGST
- SGST
- IGST
- total amount

HSN CODE

1. Extract only ONE HSN Code for the entire bill.
2. Store it in bill.hsn_code.
3. If no HSN Code is printed anywhere on the invoice,
   return an empty string.
4. Never guess the HSN Code.

ITEMS

For every product extract:

- product_name
- quantity
- unit_price
- total_price

Do NOT calculate values.
Do NOT modify values.
Extract exactly what is printed.

Return EXACTLY this JSON structure:

{
  "customer": {
    "name": "",
    "mobile_number": "",
    "address": "",
    "gst_number": ""
  },
  "vehicle": {
    "vehicle_number": ""
  },
  "bill": {
    "old_bill_number": "",
    "bill_date": "",
    "hsn_code": "",
    "subtotal": 0,
    "discount": 0,
    "cgst": 0,
    "sgst": 0,
    "igst": 0,
    "total_amount": 0
  },
  "items": [
    {
      "product_name": "",
      "quantity": 0,
      "unit_price": 0,
      "total_price": 0
    }
  ]
}
""",
            messages=[
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "image",
                            "source": {
                                "type": "base64",
                                "media_type": "image/jpeg",
                                "data": image_data,
                            },
                        },
                        {
                            "type": "text",
                            "text": """
Extract every visible field from this automobile workshop invoice.

Important:

- Return ONLY valid JSON.
- Extract exactly ONE HSN Code for the complete invoice.
- Store it inside bill.hsn_code.
- If HSN Code is not present, return "".
- Never guess values.
- Preserve spelling exactly as written.
- Preserve numbers exactly as written.
""",
                        },
                    ],
                }
            ],
        )

        response_text = message.content[0].text.strip()

        print("=" * 80)
        print(response_text)
        print("=" * 80)

        if response_text.startswith("```json"):
            response_text = response_text.replace(
                "```json",
                "",
                1,
            )

        if response_text.startswith("```"):
            response_text = response_text.replace(
                "```",
                "",
                1,
            )

        if response_text.endswith("```"):
            response_text = response_text[:-3]

        response_text = response_text.strip()

        return json.loads(response_text)