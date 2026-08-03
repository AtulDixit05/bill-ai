import os
import sys
from app.core.logger import logger

sys.path.append(
    os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )
)

import pandas as pd

from app.core.database import SessionLocal
from app.models.product import Product


EXCEL_FILE = "data/Product_Master_Data.xlsx"


def find_column(df, keyword):
    for col in df.columns:
        if keyword.lower() in col.lower():
            return col
    raise ValueError(f"Column containing '{keyword}' not found.")


def import_products():

    db = SessionLocal()

    try:

        logger.info("Reading Excel...")

        df = pd.read_excel(EXCEL_FILE)

        product_name_col = find_column(df, "Product Name")
        brand_col = find_column(df, "Brand")
        group_col = find_column(df, "Group")
        unit_col = find_column(df, "Unit")
        purchase_price_col = find_column(df, "Purchase Price")
        selling_price_col = find_column(df, "Sale Price")

        imported = 0
        skipped = 0

        products = []

        for _, row in df.iterrows():

            product_name = row[product_name_col]

            if pd.isna(product_name):
                skipped += 1
                continue

            product_name = str(product_name).strip()

            # Skip duplicate products
            existing = (
                db.query(Product)
                .filter(Product.product_name == product_name)
                .first()
            )

            if existing:
                skipped += 1
                continue

            product = Product(
                product_name=product_name,
                brand=None if pd.isna(row[brand_col]) else str(row[brand_col]).strip(),
                group_name=None if pd.isna(row[group_col]) else str(row[group_col]).strip(),
                unit=None if pd.isna(row[unit_col]) else str(row[unit_col]).strip(),
                purchase_price=0.0 if pd.isna(row[purchase_price_col]) else float(row[purchase_price_col]),
                selling_price=0.0 if pd.isna(row[selling_price_col]) else float(row[selling_price_col]),
                is_active=True,
            )

            products.append(product)
            imported += 1

        db.add_all(products)
        db.commit()

        print("\n" + "=" * 45)
        print(f"Total Rows : {len(df)}")
        logger.info(f"Imported: {imported}")
        logger.info(f"Skipped: {skipped}")
        print("Import Completed Successfully ✅")
        print("=" * 45)

    except Exception as e:
        db.rollback()
        logger.exception(e)
    finally:
        db.close()


if __name__ == "__main__":
    import_products()