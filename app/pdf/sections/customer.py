from reportlab.platypus import (
    Paragraph,
    Spacer,
    Table,
)

from app.pdf.styles import PDFStyles


class CustomerSection:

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

        customer = bill.customer
        vehicle = bill.vehicle

        data = [

            [

                Paragraph(
                    "BILL TO",
                    self.styles.section_heading,
                ),

                Paragraph(
                    "INVOICE",
                    self.styles.section_heading,
                ),

            ],

            [

                Paragraph(
                    f"<b>Name :</b> {customer.name}",
                    self.styles.value,
                ),

                Paragraph(
                    f"<b>Invoice No :</b> {bill.bill_number}",
                    self.styles.value,
                ),

            ],

            [

                Paragraph(
                    f"<b>Address :</b> {customer.address or '-'}",
                    self.styles.value,
                ),

                Paragraph(
                    f"<b>Date :</b> {bill.bill_date.strftime('%d-%m-%Y')}",
                    self.styles.value,
                ),

            ],

            [

                Paragraph(
                    f"<b>Mobile :</b> {customer.mobile_number or '-'}",
                    self.styles.value,
                ),

                Paragraph(
                    f"<b>Vehicle :</b> {vehicle.vehicle_number}",
                    self.styles.value,
                ),

            ],

            [

                Paragraph(
                    f"<b>GSTIN :</b> {customer.gst_number or '-'}",
                    self.styles.value,
                ),

                Paragraph(
                    "",
                    self.styles.value,
                ),

            ],

        ]

        table = Table(
            data,
            colWidths=[270, 270],
        )

       

        table.setStyle(
            self.styles.info_table
        )

        story.append(table)

        story.append(
            Spacer(
                1,
                14,
            )
        )