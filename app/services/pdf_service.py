from pathlib import Path

from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate

from sqlalchemy.orm import Session

from app.pdf.sections.header import HeaderSection
from app.pdf.styles import PDFStyles
from app.repositories.bill_repository import BillRepository
from app.pdf.sections.customer import CustomerSection
from app.pdf.sections.product_table import ProductTableSection
from app.pdf.sections.summary import SummarySection
from app.pdf.sections.footer import FooterSection

class PDFService:

    def __init__(
        self,
        db: Session,
    ):

        self.db = db

        self.bill_repository = BillRepository(
            db
        )

        self.output_folder = Path(
            "generated_pdfs"
        )

        self.output_folder.mkdir(
            exist_ok=True
        )

        self.styles = PDFStyles()

    def generate_pdf(
        self,
        bill_id: int,
    ) -> str:

        bill = (
            self.bill_repository.get_bill_details(
                bill_id
            )
        )

        if bill is None:

            raise ValueError(
                f"Bill {bill_id} not found."
            )

        pdf_path = (
            self.output_folder
            / f"{bill.bill_number}.pdf"
        )

        document = SimpleDocTemplate(
            str(pdf_path),
            leftMargin=15 * mm,
            rightMargin=15 * mm,
            topMargin=15 * mm,
            bottomMargin=15 * mm,
        )

        story = []

        # ==========================================
        # Header
        # ==========================================

        HeaderSection(
            self.styles
        ).build(
            story,
        )

        CustomerSection(
            self.styles
            ).build(
            story,
            bill,
        )

        ProductTableSection(
            self.styles,
        ).build(
            story,
            bill,
        )

        SummarySection(
            self.styles,
        ).build(
            story,
            bill,
        )    

        FooterSection(
            self.styles,
        ).build(
            story,
            bill,
        )    
        
        document.build(
            story
        )

        return str(
            pdf_path
        )


