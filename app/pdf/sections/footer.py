from reportlab.platypus import (
    Paragraph,
    Spacer,
    Table,
)

from app.pdf.company import (
    ACCOUNT_NAME,
    ACCOUNT_NUMBER,
    BANK_NAME,
    BRANCH,
    COMPANY_NAME,
    IFSC,
)


class FooterSection:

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

        story.append(
            Spacer(
                1,
                8,
            )
        )

        # ==========================================
        # LEFT SIDE
        # ==========================================

        left = [

            Paragraph(
                "<b>Bank Details</b>",
                self.styles.bold,
            ),

            Paragraph(
                f"""
<b>Bank :</b> {BANK_NAME}<br/>
<b>Account Name :</b> {ACCOUNT_NAME}<br/>
<b>Account Number :</b> {ACCOUNT_NUMBER}<br/>
<b>IFSC :</b> {IFSC}<br/>
<b>Branch :</b> {BRANCH}
                """,
                self.styles.normal,
            ),

            Paragraph(
                "<br/><b>Declaration</b>",
                self.styles.bold,
            ),

            Paragraph(
                "We declare that this invoice shows the actual price of the goods described and that all particulars are true and correct.",
                self.styles.normal,
            ),

        ]

        # ==========================================
        # RIGHT SIDE
        # ==========================================

        right = [

            Paragraph(
                f"<b>For {COMPANY_NAME}</b>",
                self.styles.bold,
            ),

            Paragraph(
                "<br/><br/><br/><br/>",
                self.styles.normal,
            ),

            Paragraph(
                "<b>Authorized Signature</b>",
                self.styles.bold,
            ),

        ]

        # ==========================================
        # FOOTER TABLE
        # ==========================================

        table = Table(

            [

                [
                    left,
                    right,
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