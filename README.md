# AI-First CRM – HCP Interaction Module

An AI-powered CRM application for managing Healthcare Professional (HCP) interactions using natural language. Users can describe an interaction conversationally, and the AI automatically extracts structured information, stores it in the database, generates an AI summary, and recommends the next best action.

---

# Features

- 🤖 AI-powered interaction logging
- 📝 Automatic entity extraction from natural language
- 📋 Auto-filled interaction form
- 💾 Save and update interactions
- 🔍 Search previous interactions
- 📄 AI-generated interaction summary
- 💡 AI-generated next action recommendation
- 🧠 Intent detection using LangGraph
- ⚡ FastAPI backend
- ⚛️ React + TypeScript frontend
- 🗄 PostgreSQL database

---

# Tech Stack

## Frontend

- React
- TypeScript
- Redux Toolkit
- Tailwind CSS
- Axios
- React Router
- Lucide React

## Backend

- FastAPI
- LangGraph
- LangChain
- Groq LLM
- SQLAlchemy
- PostgreSQL
- Pydantic

---

# Project Structure

```
AI-CRM/
│
├── backend/
│   ├── app/
│   │
│   ├── api/
│   ├── crud/
│   ├── models/
│   ├── schemas/
│   ├── graph/
│   ├── tools/
│   ├── services/
│   ├── ai/
│   ├── main.py
│   │
│   └── requirements.txt
│
└── frontend/
    ├── src/
    │
    ├── Feature/
    ├── redux/
    ├── services/
    ├── layouts/
    ├── Routes/
    └── App.tsx
```

---

# Installation

## 1. Clone Repository

```bash
git clone https://github.com/yourusername/ai-first-crm.git

cd ai-crm-frontend
```

---

# Backend Setup

## Navigate

```bash
cd backend
```

---

## Create Virtual Environment

Windows

```bash
python -m venv venv
```

Activate

```bash
venv\Scripts\activate
```

Mac/Linux

```bash
python3 -m venv venv

source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Configure Environment Variables

Create a `.env` file inside the backend directory.

```env
DATABASE_URL=postgresql://postgres:password@localhost:5432/ai_crm

GROQ_API_KEY=YOUR_GROQ_API_KEY
```

---

## Run Backend

```bash
uvicorn app.main:app --reload
```

Server

```
http://127.0.0.1:8000
```

Swagger Documentation

```
http://127.0.0.1:8000/docs
```

---

# Frontend Setup

Open another terminal.

Navigate

```bash
cd frontend
```

Install packages

```bash
npm install
```

Run

```bash
npm run dev
```

Frontend

```
http://localhost:5173
```

---

# Database

Create PostgreSQL database.

```sql
CREATE DATABASE ai_crm;
```

Update

```
DATABASE_URL
```

inside

```
.env
```

---

# API Endpoints

## AI

| Method | Endpoint | Description |
|---------|----------|-------------|
| POST | `/ai/chat` | AI Conversation |

---

## Interactions

| Method | Endpoint |
|---------|----------|
| POST | `/interactions` |
| GET | `/interactions` |
| GET | `/interactions/{id}` |
| PUT | `/interactions/{id}` |
| DELETE | `/interactions/{id}` |

---

# AI Workflow

```
User Prompt
      │
      ▼
React Chat UI
      │
      ▼
Axios
      │
      ▼
FastAPI
      │
      ▼
LangGraph
      │
      ▼
Intent Detection
      │
      ▼
Entity Extraction
      │
      ▼
Tool Selection
      │
      ▼
Database
      │
      ▼
Summary Generation
      │
      ▼
Recommendation Generation
      │
      ▼
Redux Store
      │
      ▼
Interaction Form
```

---

# Supported AI Tools

## 1. Log Interaction

Creates a new interaction from natural language.

Example

```
I met Dr. Rahul today to discuss Ozempic.
```

---

## 2. Edit Interaction

Updates an existing interaction.

Example

```
Update my interaction with Dr. Rahul and add Wegovy.
```

---

## 3. Search Interaction

Retrieves interactions.

Example

```
Show all interactions with Dr. Rahul.
```

---

## 4. Summarize Interaction

Generates an AI summary.

Example

```
Summarize my latest interaction with Dr. Rahul.
```

---

## 5. Recommend Next Action

Suggests follow-up actions.

Example

```
What should I do next for Dr. Rahul?
```

---

# Sample Input

```
I met Dr. Anitha on 2026-07-15 at 09:45 AM.

We discussed Ozempic and Wegovy.

I shared a patient brochure and a clinical comparison deck.

She requested another meeting on 2026-07-30.
```

---

# Expected Output

```
Intent

log_interaction

----------------------------

HCP Name

Dr. Anitha

----------------------------

Products

Ozempic
Wegovy

----------------------------

Materials

Patient Brochure
Clinical Comparison Deck

----------------------------

Summary

AI-generated summary

----------------------------

Recommendation

Schedule follow-up
Share dosage guide
```

---

# Redux State

```
interaction
│
├── hcpName
├── interactionType
├── interactionDate
├── interactionTime
├── attendees
├── topics
├── products
├── materials
├── notes
├── followUpDate
├── aiSummary
├── recommendation
├── interactionId
├── chatMessages
├── loading
└── error
```

---

# Available Scripts

Frontend

```bash
npm install

npm run dev

npm run build

npm run preview
```

Backend

```bash
pip install -r requirements.txt

uvicorn app.main:app --reload
```

---

# Future Improvements

- Authentication (JWT)
- Role-based access control
- File uploads
- Doctor dashboard
- Analytics dashboard
- Interaction timeline
- Voice interaction
- Email integration
- Calendar integration
- Multi-agent workflow
- RAG-based HCP knowledge retrieval

---

# Author

**Madesh Mohan**

GitHub

```
https://github.com/Madesh-cse
```

LinkedIn

```
https://www.linkedin.com/in/madesh-m-36130627a/
```

Portfolio

```
https://final-portfolio-psi-coral.vercel.app/
```
