from reportlab.platypus import (
    Paragraph,
    Spacer,
    Table,
)

from app.pdf.styles import PDFStyles


class ProductTableSection:

    def __init__(
        self,
        pdf_styles: PDFStyles,
    ):
        self.styles = pdf_styles

    def build(
        self,
        story,
        bill,
    ):

        data = [

            [
                "Sr",
                "Product",
                "HSN",
                "Qty",
                "Unit",
                "Rate",
                "Disc %",
                "Amount",
            ]

        ]

        for index, item in enumerate(
            bill.bill_items,
            start=1,
        ):

            product = item.product

            data.append(

                [

                    str(index),

                    product.product_name,

                    bill.hsn_code or "-",

                    str(item.quantity),

                    product.unit,

                    f"{float(item.unit_price):,.2f}",

                    f"{float(item.discount_percentage):.0f}",

                    f"{float(item.total_price):,.2f}",

                ]

            )

        table = Table(

            data,

            colWidths=[
                30,
                170,
                60,
                45,
                45,
                65,
                50,
                75,
            ],

            repeatRows=1,

        )

       

        table.setStyle(
            self.styles.product_table
        )

        story.append(table)

        story.append(
            Spacer(
                1,
                10,
            )
        )