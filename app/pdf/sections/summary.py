from reportlab.platypus import (
    Paragraph,
    Table,
)

from app.pdf.amount_to_words import amount_to_words


class SummarySection:

    def __init__(
        self,
        pdf_styles,
    ):
        self.styles = pdf_styles

    def build(
        self,
        story,
        bill,
    ):

        # ==========================================
        # LEFT SIDE
        # ==========================================

        left = [

            Paragraph(
                "<b>Amount in Words</b>",
                self.styles.bold,
            ),

            Paragraph(
                amount_to_words(
                    float(
                        bill.total_amount
                    )
                ),
                self.styles.normal,
            ),

        ]

        # ==========================================
        # RIGHT SIDE
        # ==========================================

        summary_data = [

            [
                "Subtotal",
                f"Rs. {float(bill.subtotal):,.2f}",
            ],

            [
                "CGST (9%)",
                f"Rs. {float(bill.cgst):,.2f}",
            ],

            [
                "SGST (9%)",
                f"Rs. {float(bill.sgst):,.2f}",
            ],

            [
                "Grand Total",
                f"Rs. {float(bill.total_amount):,.2f}",
            ],

        ]

        summary_table = Table(

            summary_data,

            colWidths=[
                105,
                95,
            ],

        )

        summary_table.setStyle(

            [

                (
                    "GRID",
                    (0, 0),
                    (-1, -1),
                    0.5,
                    self.styles.border,
                ),

                (
                    "FONTNAME",
                    (0, 0),
                    (-1, -2),
                    "Helvetica",
                ),

                (
                    "FONTNAME",
                    (0, -1),
                    (-1, -1),
                    "Helvetica-Bold",
                ),

                (
                    "BACKGROUND",
                    (0, -1),
                    (-1, -1),
                    self.styles.header_background,
                ),

                (
                    "LINEABOVE",
                    (0, -1),
                    (-1, -1),
                    1,
                    self.styles.primary,
                ),

                (
                    "ALIGN",
                    (1, 0),
                    (1, -1),
                    "RIGHT",
                ),

                (
                    "TOPPADDING",
                    (0, 0),
                    (-1, -1),
                    6,
                ),

                (
                    "BOTTOMPADDING",
                    (0, 0),
                    (-1, -1),
                    6,
                ),

            ]

        )

        # ==========================================
        # MAIN TABLE
        # ==========================================

        table = Table(

            [

                [
                    left,
                    summary_table,
                ]

            ],

            colWidths=[
                300,
                240,
            ],

        )

        

        table.setStyle(

            [

                (
                    "GRID",
                    (0, 0),
                    (-1, -1),
                    0.5,
                    self.styles.border,
                ),

                (
                    "VALIGN",
                    (0, 0),
                    (-1, -1),
                    "TOP",
                ),

                (
                    "TOPPADDING",
                    (0, 0),
                    (-1, -1),
                    8,
                ),

                (
                    "BOTTOMPADDING",
                    (0, 0),
                    (-1, -1),
                    8,
                ),

            ]

        )

        story.append(table)