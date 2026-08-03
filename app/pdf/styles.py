from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.enums import TA_RIGHT
from reportlab.lib.styles import (
    ParagraphStyle,
    getSampleStyleSheet,
)
from reportlab.platypus import TableStyle


class PDFStyles:

    def __init__(self):

        self.styles = getSampleStyleSheet()

        # ======================================================
        # COLORS
        # ======================================================

        self.primary = colors.HexColor("#1F2937")

        self.secondary = colors.HexColor("#4B5563")

        self.border = colors.HexColor("#CFCFCF")

        self.header_background = colors.HexColor("#F5F5F5")

        # ======================================================
        # PARAGRAPH STYLES
        # ======================================================

        self.company_name = ParagraphStyle(
            name="CompanyName",
            parent=self.styles["Heading1"],
            fontName="Helvetica-Bold",
            fontSize=17,      # 19 -> 17
            alignment=TA_CENTER,
            textColor=self.primary,
            spaceAfter=2,     # 4 -> 2
        )

        self.company_info = ParagraphStyle(
            name="CompanyInfo",
            parent=self.styles["BodyText"],
            fontName="Helvetica",
            fontSize=8.5,     # 9 -> 8.5
            alignment=TA_CENTER,
            leading=11,       # 13 -> 11
            spaceAfter=1,     # 2 -> 1
        )

        self.invoice_title = ParagraphStyle(
            name="InvoiceTitle",
            parent=self.styles["Heading1"],
            fontName="Helvetica-Bold",
            fontSize=16,      # 17 -> 16
            alignment=TA_CENTER,
            textColor=self.primary,
            spaceBefore=0,
            spaceAfter=2,
        )

        self.section_heading = ParagraphStyle(
            name="SectionHeading",
            parent=self.styles["Heading3"],
            fontName="Helvetica-Bold",
            fontSize=11,
            alignment=TA_LEFT,
            textColor=self.primary,
        )

        self.label = ParagraphStyle(
            name="Label",
            parent=self.styles["BodyText"],
            fontName="Helvetica-Bold",
            fontSize=9,
            leading=13,
            alignment=TA_LEFT,
        )

        self.value = ParagraphStyle(
            name="Value",
            parent=self.styles["BodyText"],
            fontName="Helvetica",
            fontSize=9,
            leading=13,
            alignment=TA_LEFT,
        )

        self.normal = ParagraphStyle(
            name="Normal",
            parent=self.styles["BodyText"],
            fontName="Helvetica",
            fontSize=9,
            leading=13,
            alignment=TA_LEFT,
        )

        self.small = ParagraphStyle(
            name="Small",
            parent=self.styles["BodyText"],
            fontName="Helvetica",
            fontSize=8,
            leading=11,
            alignment=TA_LEFT,
        )

        self.bold = ParagraphStyle(
            name="Bold",
            parent=self.styles["BodyText"],
            fontName="Helvetica-Bold",
            fontSize=9,
            leading=13,
            alignment=TA_LEFT,
        )

        self.right = ParagraphStyle(
            name="Right",
            parent=self.styles["BodyText"],
            fontName="Helvetica",
            fontSize=9,
            leading=13,
            alignment=TA_RIGHT,
        )

        self.right_bold = ParagraphStyle(
            name="RightBold",
            parent=self.styles["BodyText"],
            fontName="Helvetica-Bold",
            fontSize=9,
            leading=13,
            alignment=TA_RIGHT,
        )

        # ======================================================
        # CUSTOMER / INVOICE TABLE
        # ======================================================

        self.info_table = TableStyle([

            ("GRID", (0, 0), (-1, -1), 0.4, self.border),

            ("BACKGROUND", (0, 0), (-1, 0), self.header_background),

            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),

            ("BOTTOMPADDING", (0, 0), (-1, 0), 8),

            ("TOPPADDING", (0, 1), (-1, -1), 5),

            ("BOTTOMPADDING", (0, 1), (-1, -1), 5),
            
            ("VALIGN", (0, 0), (-1, -1), "TOP"),

        ])

        # ======================================================
        # PRODUCT TABLE
        # ======================================================

        self.product_table = TableStyle([

            ("GRID", (0, 0), (-1, -1), 0.4, self.border),

            ("BACKGROUND", (0, 0), (-1, 0), self.header_background),

            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),

            ("FONTSIZE", (0, 0), (-1, -1), 9),

            ("BOTTOMPADDING", (0, 0), (-1, 0), 8),

            ("TOPPADDING", (0, 1), (-1, -1), 6),

            ("BOTTOMPADDING", (0, 1), (-1, -1), 6),

            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),

            ("ALIGN", (0, 0), (0, -1), "CENTER"),

            ("ALIGN", (2, 0), (4, -1), "CENTER"),

            ("ALIGN", (5, 0), (-1, -1), "RIGHT"),

        ])

        # ======================================================
        # SUMMARY TABLE
        # ======================================================

        self.summary_table = TableStyle([

            ("GRID", (0, 0), (-1, -1), 0.4, self.border),

            ("FONTNAME", (0, 0), (-1, -2), "Helvetica"),

            ("FONTNAME", (0, -1), (-1, -1), "Helvetica-Bold"),

            ("TOPPADDING", (0, 0), (-1, -1), 7),

            ("BOTTOMPADDING", (0, 0), (-1, -1), 7),

            ("ALIGN", (1, 0), (1, -1), "RIGHT"),

        ])

        # ======================================================
        # FOOTER TABLE
        # ======================================================

        self.footer_table = TableStyle([

            ("GRID", (0, 0), (-1, -1), 0.4, self.border),

            ("TOPPADDING", (0, 0), (-1, -1), 8),

            ("BOTTOMPADDING", (0, 0), (-1, -1), 8),

            ("VALIGN", (0, 0), (-1, -1), "TOP"),

        ])