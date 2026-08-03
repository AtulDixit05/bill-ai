# Bill-AI

An AI-powered automobile workshop billing system built with FastAPI.

## Features

- AI-based handwritten bill OCR using Claude
- Intelligent product matching
- OCR memory learning
- Customer management
- Vehicle management
- Product management
- GST calculation
- Professional PDF invoice generation
- Automatic PDF generation
- Bill review workflow
- REST APIs
- Alembic database migrations

---

## Tech Stack

- Python 3.13
- FastAPI
- SQLAlchemy
- SQLite
- Alembic
- ReportLab
- Anthropic Claude API

---

## Project Structure

```
app/
├── api/
├── core/
├── models/
├── repositories/
├── schemas/
├── services/
├── pdf/

alembic/
scripts/
tests/
data/
```

---

## Setup

```bash
git clone <repository>

cd bill-ai

python -m venv venv

pip install -r requirements.txt

alembic upgrade head

uvicorn app.main:app --reload
```

---

## Current Status

### Backend

- ✅ Complete

### Frontend

- 🚧 Under Development

---

## Upcoming Features

- React Frontend
- Dashboard
- Invoice History
- Search & Filters
- Analytics

---

## Version

**Backend v1.0**