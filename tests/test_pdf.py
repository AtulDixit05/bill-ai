from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.services.pdf_service import PDFService

engine = create_engine("sqlite:///bill_ai.db")

SessionLocal = sessionmaker(bind=engine)

db = SessionLocal()

pdf = PDFService(db)

path = pdf.generate_pdf(2)

print(path)