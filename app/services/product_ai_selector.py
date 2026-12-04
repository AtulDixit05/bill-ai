import json
import os

import anthropic
from dotenv import load_dotenv

load_dotenv()


class ProductAISelector:

    def __init__(self):

        self.client = anthropic.AsyncAnthropic(
            api_key=os.getenv("ANTHROPIC_API_KEY")
        )

    async def choose_product(
        self,
        ocr_product_name: str,
        quantity,
        unit_price,
        products: list,
    ) -> dict:

        product_list = []

        for match in products:

            product = match["product"]

            product_list.append(
                {
                    "id": product.id,
                    "product_name": product.product_name,
                    "group_name": product.group_name,
                    "brand": product.brand,
                    "hsn_code": product.hsn_code,
                    "selling_price": float(product.selling_price),
                    "rapidfuzz_score": round(
                        match["score"],
                        2,
                    ),
                }
            )

        print("\n" + "=" * 100)
        print("OCR PRODUCT")
        print(ocr_product_name)
        print(f"Quantity : {quantity}")
        print(f"Unit Price : {unit_price}")

        print("\nTOP CANDIDATES\n")

        for i, product in enumerate(product_list, start=1):
            print(f"{i}. {product}")

        print("=" * 100)

        prompt = f"""
You are a senior automobile spare-parts expert with years of experience.

Your responsibility is NOT to always select a product.

Your responsibility is to PREVENT incorrect automatic matches.

A wrong automatic match is MUCH WORSE than asking the user.

--------------------------------------------------------------------

OCR extracted:

Product Name : {ocr_product_name}

Quantity : {quantity}

Unit Price : {unit_price}

--------------------------------------------------------------------

Candidate Products

{json.dumps(product_list, indent=2)}

--------------------------------------------------------------------

Matching Rules

1. Compare PRODUCT MEANING, not only spelling.

2. Ignore OCR spelling mistakes.

3. Ignore punctuation.

4. Ignore spaces.

5. RapidFuzz score is ONLY a hint.

6. Selling price is ONLY supporting evidence.

7. Brand, Group and Product Name are much more important than price.

8. The OCR product MAY NOT exist in the candidate list.

9. If none of the candidates represent the SAME automobile spare part,
   return matched=false.

10. NEVER choose the closest spelling if it represents a different spare part.

11. If two or more candidates look reasonable,
    return matched=false.

12. When in doubt,
    ALWAYS return matched=false.

13. Conservative decisions are preferred.

--------------------------------------------------------------------

Confidence Guide

95-100
Very confident.
Same automobile spare part.

85-94
Not confident enough.
Return matched=false.

Below 85
Return matched=false.

--------------------------------------------------------------------

Return ONLY valid JSON.

If matched:

{{
    "matched": true,
    "confidence": 97,
    "product_id": 123,
    "reason": "OCR and candidate represent the same automobile spare part."
}}

If NOT matched:

{{
    "matched": false,
    "confidence": 72,
    "reason": "Not confident enough for automatic selection."
}}
"""

        message = await self.client.messages.create(
            model="claude-sonnet-4-5",
            max_tokens=500,
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
        )

        response = ""

        for block in message.content:

            if hasattr(block, "text"):
                response += block.text

        response = response.strip()

        if response.startswith("```json"):
            response = response.replace(
                "```json",
                "",
            )

        if response.startswith("```"):
            response = response.replace(
                "```",
                "",
            )

        if response.endswith("```"):
            response = response[:-3]

        response = response.strip()

        print("\nCLAUDE RESPONSE\n")
        print(response)
        print("=" * 100)

        return json.loads(response)