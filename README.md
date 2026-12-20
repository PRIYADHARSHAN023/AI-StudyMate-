# AI StudyMate — Document Q&A + Learning Companion

> **DevNest.code Gen AI Internship Project**  
> Turn uploaded PDF study materials into a source-backed learning experience: ask questions with page citations, understand concepts, practise with quizzes, revise with flashcards, and track weak topics.

---

## Project Status
- [x] **Phase 1 (Dec 19, 2026):** Problem Scope, Tech Stack, Architecture Design & Planning Report
- [ ] **Phase 2:** PDF Ingestion (PyMuPDF), Chunking & ChromaDB Vector Indexing
- [ ] **Phase 3:** Source-Backed Q&A, Summaries, Explanations, Quizzes & Flashcards
- [ ] **Phase 4:** SQLite Progress Tracking & Weak-Topic Analytics Dashboard

---

## Core Modules
1. **PDF Document Processing:** Extracts text with page-level metadata and splits into searchable semantic chunks.
2. **Source-Backed Document Q&A:** Retrieves relevant passages and answers strictly from uploaded files with exact file names and page numbers.
3. **Explanations & Summaries:** Simplifies complex topics with examples and generates topic-wise revision notes.
4. **Quizzes & Flashcards:** Generates MCQs, short-answer questions (with explanations), and active-recall flashcards.
5. **Learning Progress Tracking:** Logs quiz scores in SQLite, maps mistakes to topics, and highlights weak areas.
6. **Grounded Guardrails:** Prevents hallucinations by clearly stating when information is unavailable in the uploaded material.

---

## Technology Stack
* **Frontend & Language:** Python 3.11+, Streamlit
* **PDF Parsing:** PyMuPDF (`fitz`)
* **RAG Orchestration:** LangChain
* **Embeddings:** `all-MiniLM-L6-v2` (Sentence-Transformers)
* **Vector Database:** ChromaDB (Local Persistent)
* **LLM API:** Groq API (`llama-3.3-70b-versatile`) / Gemini 2.5 Flash
* **Progress Database:** SQLite3
* **Security:** `python-dotenv` (`.env` excluded via `.gitignore`)

---

## System Architecture Flow
`Streamlit UI` → `PyMuPDF Extraction` → `Text Chunking` → `MiniLM Embeddings` → `ChromaDB Vector Store` → `Top-K Retrieval` → `Grounded LLM` → `Learning Modules (Q&A, Quiz, Flashcards)` → `SQLite Progress DB`

---

## Repository Structure (Planned)
```text
AI-StudyMate/
├── docs/                  # Planning report & architecture diagrams
├── app.py                 # Main Streamlit web interface
├── rag_engine.py          # PDF processing, embeddings & ChromaDB retrieval
├── learning_tools.py      # Summarizer, explainer, quiz & flashcard generators
├── database.py            # SQLite quiz history & weak-topic analytics
├── requirements.txt       # Python dependencies
├── .env.example           # Environment variable template (no real keys)
└── .gitignore             # Excludes .env, venv, and local DB files
```

*(Setup and run instructions will be updated upon completion of Phase 2.)*
