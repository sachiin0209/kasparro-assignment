📌 kasparro-assignment — ETL + Flask API + Gemini + Docker

This project is a complete ETL (Extract-Transform-Load) pipeline built using Python, Flask, PostgreSQL, Docker, and Google Gemini 2.5 Flash.
It ingests data from CSV, RSS feeds, and Gemini AI, unifies the structure, stores everything in PostgreSQL, and exposes APIs to query the processed data.

🚀 Features
✅ ETL from multiple sources

CSV ingestion

RSS news ingestion

Gemini 2.5 Flash AI integration
Generates motivational lines for developers.

✅ Data validation using Pydantic

All records are normalized into a unified schema.

✅ PostgreSQL as persistent storage

Tables:

raw_data

unified_data

✅ REST API built with Flask

Endpoints for:

Health check

Fetching unified data

Running ETL jobs

✅ Fully containerized

Uses:

docker-compose for DB + app

Isolated environment inside container (no local dependencies)

✅ Automated Testing (pytest)

Includes:

ETL pipeline tests

Gemini API test

API route tests

📁 Project Structure
kasparro-assignment/
│
├── api/
│   ├── __init__.py
│   └── routes.py
│
├── core/
│   ├── config.py
│   ├── db.py
│   ├── init_db.py
│   └── utils.py
│
├── ingestion/
│   ├── api_source.py
│   ├── csv_source.py
│   ├── rss_source.py
│   └── etl.py
│
├── schemas/
│   └── unified.py
│
├── services/
│   └── etl_runner.py
│
├── tests/
│   ├── test_api.py
│   ├── test_etl.py
│   └── test_gemini.py
│
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
├── sample.csv
├── main.py
└── README.md

⚙️ Environment Variables

Create a .env file (this file is ignored in Git):

GEMINI_API_KEY=your_api_key_here

🐳 Run the Project with Docker
1. Start containers
docker compose up --build

2. Stop containers
docker compose down -v

🔥 API Endpoints
1️⃣ Health Check
GET /health


Response:

{"status": "running", "db": "ok"}

2️⃣ Get unified data
GET /data


Supports pagination:

GET /data?page=1&page_size=50

3️⃣ Run ETL manually
POST /run-etl


Triggers CSV + RSS + Gemini ingestion.

🤖 Gemini Integration

Gemini model used:

models/gemini-2.5-flash


Purpose:

Generate short motivational lines for coders

Stored in raw_data and unified_data

🧪 Running Tests
Run tests inside Docker:
docker compose run --rm app pytest -q


All tests must pass:

ETL load/transform tests

Gemini API test

API endpoint tests

🗄️ Database Tables
raw_data
id	source	text	created_at
unified_data

Structured validated records used by frontend/API.

📌 Requirements
Flask
psycopg2-binary
SQLAlchemy
pydantic
requests
feedparser
google-generativeai
python-dotenv
pytest

🙌 Author

Sachin Sharma
