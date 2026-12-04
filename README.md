# Bill-AI

An AI-powered automobile shop billing system built with FastAPI.

Bill-AI helps automobile spare-parts shops convert handwritten bills into structured invoice data using AI-powered extraction and generate professional PDF invoices.

## Features

-   AI-based handwritten bill extraction using Anthropic Claude
-   Intelligent product matching
-   OCR memory learning
-   Customer management
-   Vehicle management
-   Product management
-   GST calculation
-   Professional PDF invoice generation
-   Bill review workflow
-   REST APIs
-   Alembic database migrations

## Tech Stack

-   Python 3.13
-   FastAPI
-   SQLAlchemy
-   Pydantic Settings
-   SQLite for local development
-   PostgreSQL for production
-   Alembic
-   Anthropic Claude API
-   ReportLab

## Project Structure

``` text
bill-ai/
├── app/
│   ├── api/
│   ├── core/
│   ├── models/
│   ├── repositories/
│   ├── schemas/
│   ├── services/
│   └── pdf/
├── alembic/
├── scripts/
├── tests/
├── data/
├── .env.example
├── .gitignore
├── alembic.ini
├── requirements.txt
└── README.md
```

## Getting Started

### Prerequisites

-   Python 3.13
-   Git
-   An Anthropic API key

### 1. Clone the repository

``` bash
git clone https://github.com/AtulDixit05/bill-ai.git
cd bill-ai
```

### 2. Create a virtual environment

``` bash
python -m venv venv
```

### 3. Activate the virtual environment

**Windows PowerShell**

``` powershell
.\venv\Scripts\Activate.ps1
```

**Linux / macOS**

``` bash
source venv/bin/activate
```

### 4. Install dependencies

``` bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a local `.env` file from the example:

**Windows PowerShell**

``` powershell
Copy-Item .env.example .env
```

**Linux / macOS**

``` bash
cp .env.example .env
```

Open `.env` and configure your values. At minimum, provide your
Anthropic API key:

``` env
ANTHROPIC_API_KEY=your_anthropic_api_key
```

For local SQLite development, use:

``` env
DATABASE_URL=sqlite:///./bill_ai.db
```

The `.env` file contains local secrets and should never be committed to
Git.

### 6. Initialize the database

Run the Alembic migrations:

``` bash
alembic upgrade head
```

This creates or updates the database schema using the migration history
included in the repository.

### 7. Start the application

``` bash
uvicorn app.main:app --reload
```

By default, the API is available at:

-   API: http://127.0.0.1:8000
-   Swagger UI: http://127.0.0.1:8000/docs
-   ReDoc: http://127.0.0.1:8000/redoc

## Database Configuration

### Local development --- SQLite

``` env
DATABASE_URL=sqlite:///./bill_ai.db
```

### Production --- PostgreSQL

Example connection string:

``` env
DATABASE_URL=postgresql+psycopg://username:password@host:5432/database_name
```

Set production credentials through your deployment platform's
environment variables or secret manager. Do not commit production
credentials.

Apply database migrations in the target environment with:

``` bash
alembic upgrade head
```

## Current Status

### Backend

-   FastAPI backend --- Backend v1.0

### Frontend

-   Flutter frontend --- Under Development

## Planned Features

-   Flutter UI integration
-   Dashboard
-   Invoice history
-   Search and filters
-   Analytics

## Version

**Backend v1.0**
