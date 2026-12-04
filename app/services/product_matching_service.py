from rapidfuzz import fuzz
from sqlalchemy.orm import Session

from app.repositories.ocr_memory_repository import OCRMemoryRepository
from app.repositories.product_repository import ProductRepository
from app.services.product_ai_selector import ProductAISelector


class ProductMatchingService:

    def __init__(self, db: Session):

        self.db = db

        self.product_repository = ProductRepository(db)
        self.ocr_memory_repository = OCRMemoryRepository(db)

        self.ai_selector = ProductAISelector()

    def _calculate_score(
        self,
        extracted_name: str,
        product_name: str,
    ) -> float:

        extracted_name = extracted_name.lower().strip()
        product_name = product_name.lower().strip()

        ratio = fuzz.ratio(
            extracted_name,
            product_name,
        )

        partial = fuzz.partial_ratio(
            extracted_name,
            product_name,
        )

        token_sort = fuzz.token_sort_ratio(
            extracted_name,
            product_name,
        )

        token_set = fuzz.token_set_ratio(
            extracted_name,
            product_name,
        )

        return (
            ratio * 0.30
            + partial * 0.10
            + token_sort * 0.30
            + token_set * 0.30
        )

    async def match_product(
        self,
        extracted_product_name: str,
        quantity,
        unit_price,
    ) -> dict:

        # --------------------------------------------------
        # OCR Memory
        # --------------------------------------------------

        memory = self.ocr_memory_repository.get_by_ocr_text(
            extracted_product_name
        )

        if memory:

            return {
                "status": "OCR_MEMORY",
                "confidence": 100,
                "product": memory.product,
            }

        # --------------------------------------------------
        # Exact Match
        # --------------------------------------------------

        exact = self.product_repository.get_product_by_name(
            extracted_product_name
        )

        if exact:

            return {
                "status": "EXACT_MATCH",
                "confidence": 100,
                "product": exact,
            }

        # --------------------------------------------------
        # RapidFuzz
        # --------------------------------------------------

        products = self.product_repository.get_all_products(
            limit=10000,
        )

        matches = []

        for product in products:

            score = self._calculate_score(
                extracted_product_name,
                product.product_name,
            )

            matches.append(
                {
                    "product": product,
                    "score": score,
                }
            )

        matches.sort(
            key=lambda x: x["score"],
            reverse=True,
        )

        top_matches = matches[:10]

        # --------------------------------------------------
        # AI Selection
        # --------------------------------------------------

        ai_result = await self.ai_selector.choose_product(
            extracted_product_name,
            quantity,
            unit_price,
            top_matches,
        )

        if (ai_result["matched"] and ai_result.get("confidence", 0) >= 95 ):

            for match in top_matches:

                if match["product"].id == ai_result["product_id"]:

                    return {
                        "status": "AI_SELECTED",
                        "confidence": match["score"],
                        "product": match["product"],
                    }

        # --------------------------------------------------
        # User Selection
        # --------------------------------------------------

        return {
            "status": "USER_SELECTION_REQUIRED",
            "product": None,
        }