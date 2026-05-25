# AI Chatbot with Observability

A lightweight LLM chatbot application built using:

- React + Vite
- FastAPI
- MongoDB
- Groq API

## Features

- Multi-turn conversation
- Inference logging
- Token usage tracking
- Latency tracking
- MongoDB storage
- Modern chatbot UI

## Tech Stack

Frontend:
- React
- Tailwind CSS

Backend:
- FastAPI
- Groq API

Database:
- MongoDB Atlas

## Run Frontend

```bash
cd frontend
npm install
npm run dev
```

## Run Backend

```bash
cd backend

venv\Scripts\activate

uvicorn app.main:app --reload
```

## Environment Variables

Create `.env` inside backend:

```env
MONGO_URI=your_mongodb_uri
DATABASE_NAME=llm_logs_db
GROQ_API_KEY=your_api_key
```