from fastapi import APIRouter

from app.api.health import router as health_router
from app.api.shop_settings import router as shop_settings_router
from app.api.product import router as product_router
from app.api.customer import router as customer_router
from app.api.vehicle import router as vehicle_router
from app.api.bill import router as bill_router
from app.api.ocr import router as ocr_router
from app.api.product_matching import router as product_matching
from app.api.ocr_memory import router as ocr_memory
from app.api.bill_review import router as bill_review
from app.api.bill_calculation import router as bill_calculation_router

router = APIRouter()

router.include_router(health_router)
router.include_router(shop_settings_router)
router.include_router(product_router)
router.include_router(customer_router)
router.include_router(vehicle_router)
router.include_router(bill_router)
router.include_router(ocr_router)
router.include_router(product_matching)
router.include_router(ocr_memory)
router.include_router(bill_review)
router.include_router(bill_calculation_router)
