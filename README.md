# PR Agency RAG App

A full-stack RAG-based application that helps clients find the best-fit media/influencer profiles using conversational search.

## Prerequisites
- Node.js 18+
- Python 3.10+
- Docker

## Setup
1. Copy `.env.example` to `.env` and add your OpenAI key.
2. Start PostgreSQL + pgvector:
   - `docker-compose up -d`
3. Backend setup:
   - `cd backend`
   - `pip install -r requirements.txt`
   - `python seed.py`
   - `uvicorn main:app --reload --port 8000`
4. Frontend setup:
   - `cd ../frontend`
   - `npm install`
   - `npm run dev`
5. Open `http://localhost:3000`

## Notes
- All backend routes are async.
- Profiles are embedded using `text-embedding-3-small`.
- The chatbot uses `gpt-4o` with structured intent extraction.
