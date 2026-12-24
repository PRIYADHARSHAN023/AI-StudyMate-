# AI StudyMate — Document Q&A + Learning Companion

> **DevNest.code Gen AI Internship Project**  
> Turn uploaded PDF study materials into a source-backed learning experience: ask questions with page citations, understand concepts, practise with quizzes, revise with flashcards, and track weak topics.

---

## Project Status
- [x] **Phase 1 (Dec 19, 2026):** Problem Scope, Tech Stack, Architecture Design & Planning Report
- [x] **Phase 2:** PDF Ingestion (PyMuPDF), Chunking & ChromaDB Vector Indexing
- [x] **Phase 3:** Streamlit Frontend UI for PDF Upload, Cited Q&A, Summary, Quiz, Flashcards & Progress Dashboard
- [ ] **Phase 4:** Full Live Backend Integration & Deployment

---

## Core Modules
1. **PDF Document Processing:** Extracts text with page-level metadata (`file_name`, 1-based `page_number`) via PyMuPDF (`fitz`) and splits into searchable semantic chunks.
2. **Source-Backed Document Q&A:** Retrieves relevant passages from ChromaDB and answers strictly from uploaded files with exact file names and page numbers.
3. **Explanations & Summaries:** Generates structured topic-wise revision notes and simplifies complex concepts with relatable examples.
4. **Quizzes & Flashcards:** Generates 5-question MCQs (with explanations) and interactive Front/Back active-recall flashcards.
5. **Learning Progress Tracking:** Logs quiz scores in SQLite (`studymate_progress.db`), maps mistakes to topics, and highlights weak areas.
6. **Grounded Guardrails:** Prevents hallucinations by clearly stating when information is unavailable in the uploaded material.

---

## Technology Stack
* **Frontend & Language:** Python 3.11+, Streamlit
* **PDF Parsing:** PyMuPDF (`fitz`)
* **Chunking & Embeddings:** `langchain-text-splitters`, `langchain-huggingface` (`sentence-transformers/all-MiniLM-L6-v2`)
* **Vector Database:** ChromaDB (Local Persistent)
* **LLM Engine:** Google AI Studio `google-genai` SDK (`gemini-2.5-flash`)
* **Progress Database:** SQLite3
* **Security:** `python-dotenv` (`.env` excluded via `.gitignore`)

---

## Local Setup & Run Instructions

```bash
# 1. Clone the repository
git clone https://github.com/PRIYADHARSHAN023/AI-StudyMate-.git
cd AI-StudyMate-

# 2. Create and activate virtual environment
python -m venv venv
# Windows PowerShell:
.\venv\Scripts\Activate.ps1

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure environment variables
cp .env.example .env
# Add your GEMINI_API_KEY inside .env

# 5. Run the Streamlit app
streamlit run app.py
```
