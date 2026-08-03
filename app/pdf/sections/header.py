from reportlab.platypus import (
    Paragraph,
    Spacer,
    Table,
)

from app.pdf.company import (
    ADDRESS,
    BUSINESS_DESCRIPTION,
    COMPANY_NAME,
    GSTIN,
    PAN,
    PHONE,
)


class HeaderSection:

    def __init__(self, pdf_styles):

        self.styles = pdf_styles

    def build(
        self,
        story,
    ):

        # =====================================================
        # Company Name
        # =====================================================

        story.append(
            Paragraph(
                COMPANY_NAME,
                self.styles.company_name,
            )
        )

        # =====================================================
        # Business Description
        # =====================================================

        story.append(
            Paragraph(
                BUSINESS_DESCRIPTION,
                self.styles.company_info,
            )
        )

        story.append(
            Spacer(1, 1)
        )

        # =====================================================
        # Address
        # =====================================================

        story.append(
            Paragraph(
                ADDRESS.replace("\n", " "),
                self.styles.company_info,
            )
        )

        story.append(
            Spacer(1, 4)
        )

        # =====================================================
        # Phone | GSTIN | PAN
        # =====================================================

        info_table = Table(

            [[
                f"Phone : {PHONE}",
                f"GSTIN : {GSTIN}",
                f"PAN : {PAN}",
            ]],

            colWidths=[175, 185, 175],

        )

        info_table.setStyle([

            ("GRID", (0, 0), (-1, -1), 0.4, self.styles.border),

            ("ALIGN", (0, 0), (-1, -1), "CENTER"),

            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),

            ("FONTNAME", (0, 0), (-1, -1), "Helvetica-Bold"),

            ("FONTSIZE", (0, 0), (-1, -1), 9),

            ("TOPPADDING", (0, 0), (-1, -1), 5),

            ("BOTTOMPADDING", (0, 0), (-1, -1), 5),

        ])

        story.append(info_table)

        story.append(
            Spacer(1, 5)
        )

        # =====================================================
        # TAX INVOICE
        # =====================================================

        title_table = Table(

            [[
                "",
                "TAX INVOICE",
                "",
            ]],

            colWidths=[190, 160, 190],

        )

        title_table.setStyle([

            ("LINEABOVE", (0, 0), (0, 0), 0.8, self.styles.primary),

            ("LINEABOVE", (2, 0), (2, 0), 0.8, self.styles.primary),

            ("ALIGN", (0, 0), (-1, -1), "CENTER"),

            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),

            ("FONTNAME", (1, 0), (1, 0), "Helvetica-Bold"),

            ("FONTSIZE", (1, 0), (1, 0), 14),

            ("TEXTCOLOR", (1, 0), (1, 0), self.styles.primary),

            ("TOPPADDING", (0, 0), (-1, -1), 2),

            ("BOTTOMPADDING", (0, 0), (-1, -1), 2),

        ])

        story.append(title_table)

        story.append(
            Spacer(1, 4)
        )