"""AI StudyMate — Session 3 Frontend UI (Self-Contained Demo Mode)."""

import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="AI StudyMate — Document Q&A & Learning Companion",
    page_icon="📚",
    layout="wide",
)

# ---------------------------------------------------------------------------
# Realistic Dummy Data (Session 3 Frontend Prototype)
# ---------------------------------------------------------------------------
DEMO_SUMMARY = """
### Topic-wise Summary
1. **Retrieval-Augmented Generation (RAG):** Combines dense vector retrieval with LLM generation so answers are grounded in uploaded study PDFs rather than parametric memory alone.
2. **Document Chunking & Embeddings:** Splitting documents into overlapping 800-character chunks preserves context across boundaries; `all-MiniLM-L6-v2` maps each chunk to a 384-dimensional vector.
3. **Active Recall & Spaced Testing:** Self-testing via MCQs and Front/Back flashcards strengthens memory retention and exposes weak topics early.

### Quick Revision Bullets
- **PyMuPDF (`fitz`)** extracts text page-by-page with 1-based page metadata.
- **ChromaDB** stores embeddings locally for fast cosine-similarity top-k search.
- **Grounded Prompting** prevents hallucinations by rejecting out-of-context queries.
"""

DEMO_QUIZ = [
    {
        "question": "Why is overlapping text chunking (e.g., 800 chars with 150 overlap) used in RAG?",
        "options": [
            "To reduce the total number of pages in a PDF",
            "To preserve semantic context across chunk boundaries",
            "To encrypt the vector database",
            "To skip stop-words during embedding",
        ],
        "correct_answer": "To preserve semantic context across chunk boundaries",
        "explanation": "Overlap ensures sentences or concepts split at a boundary remain intact in adjacent chunks.",
        "topic": "RAG Architecture",
    },
    {
        "question": "Which library extracts text with page-level metadata in AI StudyMate?",
        "options": ["NumPy", "PyMuPDF (fitz)", "SQLite3", "Matplotlib"],
        "correct_answer": "PyMuPDF (fitz)",
        "explanation": "PyMuPDF (fitz) reads PDFs page-by-page and preserves exact 1-based page numbers.",
        "topic": "PDF Processing",
    },
    {
        "question": "What is the embedding dimension of sentence-transformers/all-MiniLM-L6-v2?",
        "options": ["128", "384", "768", "1536"],
        "correct_answer": "384",
        "explanation": "all-MiniLM-L6-v2 produces compact 384-dimensional dense vectors.",
        "topic": "Vector Embeddings",
    },
    {
        "question": "How does AI StudyMate prevent LLM hallucinations during Q&A?",
        "options": [
            "By increasing model temperature to 1.0",
            "By using a strict grounding prompt that replies 'not available' when context is missing",
            "By disabling vector retrieval",
            "By storing answers in browser cookies",
        ],
        "correct_answer": "By using a strict grounding prompt that replies 'not available' when context is missing",
        "explanation": "Strict grounding forces the model to answer only from retrieved PDF chunks.",
        "topic": "Grounded Guardrails",
    },
    {
        "question": "Which database tracks quiz scores and weak topics locally?",
        "options": ["PostgreSQL", "MongoDB", "SQLite3", "Redis"],
        "correct_answer": "SQLite3",
        "explanation": "SQLite3 provides lightweight local persistence for quiz history and weak-topic analytics.",
        "topic": "Progress Analytics",
    },
]

DEMO_FLASHCARDS = [
    {
        "front": "What does RAG stand for and why is it used?",
        "back": "Retrieval-Augmented Generation — retrieves relevant document chunks first so the LLM generates grounded, source-cited answers.",
        "topic": "RAG Architecture",
    },
    {
        "front": "What metadata does PyMuPDF preserve for every chunk?",
        "back": "Exact source file_name and 1-based page_number for accurate citations.",
        "topic": "PDF Processing",
    },
    {
        "front": "What is the role of ChromaDB in AI StudyMate?",
        "back": "Local persistent vector store that indexes chunk embeddings and performs top-k similarity search.",
        "topic": "Vector Embeddings",
    },
    {
        "front": "How are weak areas detected in the Progress Dashboard?",
        "back": "Topics with average quiz accuracy below 70% are flagged under 'Weak Areas Needing Revision'.",
        "topic": "Progress Analytics",
    },
]

DEMO_HISTORY = [
    {"Date": "2026-12-20 10:15", "Topic": "Neural Networks", "Correct": 4, "Wrong": 1, "Total": 5, "Score": 80.0},
    {"Date": "2026-12-21 14:30", "Topic": "Backpropagation", "Correct": 2, "Wrong": 3, "Total": 5, "Score": 40.0},
    {"Date": "2026-12-22 16:45", "Topic": "Vector Embeddings", "Correct": 5, "Wrong": 0, "Total": 5, "Score": 100.0},
    {"Date": "2026-12-23 11:20", "Topic": "Attention Mechanism", "Correct": 3, "Wrong": 2, "Total": 5, "Score": 60.0},
    {"Date": "2026-12-24 09:50", "Topic": "RAG Architecture", "Correct": 4, "Wrong": 1, "Total": 5, "Score": 80.0},
]

# ---------------------------------------------------------------------------
# Session State Initialization
# ---------------------------------------------------------------------------
defaults = {
    "processed_files": [],
    "total_pages": 0,
    "chat_history": [],
    "summary_text": "",
    "concept_explanation": "",
    "quiz_submitted": False,
    "quiz_result": None,
    "card_index": 0,
    "card_flipped": False,
    "progress_history": list(DEMO_HISTORY),
}
for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v

# ---------------------------------------------------------------------------
# 1. Sidebar — PDF Upload & Status
# ---------------------------------------------------------------------------
with st.sidebar:
    st.title("📚 AI StudyMate")
    st.caption("Document Q&A + Learning Companion")

    uploaded_files = st.file_uploader(
        "Upload Study PDF(s)",
        type=["pdf"],
        accept_multiple_files=True,
    )

    if st.button("Process Document", type="primary", use_container_width=True):
        if not uploaded_files:
            st.warning("Please upload at least one PDF file first.")
        else:
            with st.spinner("Processing PDFs (Demo UI Mode)..."):
                st.session_state.processed_files = [
                    {"name": f.name, "pages": 12} for f in uploaded_files
                ]
                st.session_state.total_pages = 12 * len(uploaded_files)
                st.success("Documents processed in Demo UI Mode!")

    st.divider()
    st.subheader("System Status")
    with st.container(border=True):
        st.markdown("**Active Mode:** `Demo UI Mode`")
        if st.session_state.processed_files:
            file_list = ", ".join(
                f"{f['name']} ({f['pages']}p)" for f in st.session_state.processed_files
            )
            st.markdown(f"**Uploaded File(s):** {file_list}")
            st.markdown(f"**Total Pages:** {st.session_state.total_pages}")
        else:
            st.markdown("**Uploaded File(s):** None yet")
            st.markdown("**Total Pages:** 0")

# ---------------------------------------------------------------------------
# Main Header & 4 Tabs
# ---------------------------------------------------------------------------
st.title("AI StudyMate — Document Q&A & Learning Companion")

tab_qa, tab_summary, tab_quiz, tab_progress = st.tabs(
    [
        "💬 Chat Q&A",
        "📝 Summary & Concept Explainer",
        "🎯 Quiz & Flashcards",
        "📊 Progress Dashboard",
    ]
)

# ---------------------------------------------------------------------------
# 2. Tab 1 — Chat Q&A
# ---------------------------------------------------------------------------
with tab_qa:
    st.subheader("Source-Backed Document Q&A")
    st.caption("Ask questions about your uploaded PDFs. Every answer includes exact file and page citations.")

    for msg in st.session_state.chat_history:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
            if msg["role"] == "assistant" and msg.get("citations"):
                with st.container(border=True):
                    st.info(f"**Sources:** {msg['citations']}")

    user_query = st.chat_input("Ask a question from your study material...")
    if user_query:
        st.session_state.chat_history.append({"role": "user", "content": user_query})
        with st.chat_message("user"):
            st.markdown(user_query)

        sample_name = (
            st.session_state.processed_files[0]["name"]
            if st.session_state.processed_files
            else "Lecture_Notes_RAG.pdf"
        )
        answer = (
            "Based on your study material, Retrieval-Augmented Generation (RAG) "
            "retrieves top-k relevant chunks from ChromaDB using `all-MiniLM-L6-v2` "
            "embeddings and grounds the LLM response strictly in those passages."
        )
        citations = f"{sample_name} — Page 3, Page 5"

        with st.chat_message("assistant"):
            st.markdown(answer)
            with st.container(border=True):
                st.info(f"**Sources:** {citations}")

        st.session_state.chat_history.append(
            {"role": "assistant", "content": answer, "citations": citations}
        )

# ---------------------------------------------------------------------------
# 3. Tab 2 — Summary & Concept Explainer
# ---------------------------------------------------------------------------
with tab_summary:
    st.subheader("Structured Notes Summary & Concept Explainer")
    col_sum, col_exp = st.columns(2)

    with col_sum:
        st.markdown("#### Document Summary")
        if st.button("Generate Summary", type="primary", use_container_width=True):
            st.session_state.summary_text = DEMO_SUMMARY
        if st.session_state.summary_text:
            with st.container(border=True):
                st.markdown(st.session_state.summary_text)

    with col_exp:
        st.markdown("#### Simplify a Concept")
        concept_input = st.text_input(
            "Enter a difficult topic or term",
            placeholder="e.g., Backpropagation, Attention Mechanism, Cosine Similarity",
        )
        if st.button("Simplify Concept", use_container_width=True):
            if not concept_input.strip():
                st.warning("Please enter a concept name.")
            else:
                st.session_state.concept_explanation = (
                    f"### Simple Explanation: {concept_input}\n"
                    f"**Intuition:** Think of **{concept_input}** like organizing a library index "
                    "so you can jump straight to the exact page you need.\n\n"
                    "**Example:** Instead of reading an entire 300-page textbook for one formula, "
                    "you check the index, go to Page 42, and read only that paragraph."
                )
        if st.session_state.concept_explanation:
            with st.container(border=True):
                st.markdown(st.session_state.concept_explanation)

# ---------------------------------------------------------------------------
# 4. Tab 3 — Quiz & Flashcards
# ---------------------------------------------------------------------------
with tab_quiz:
    st.subheader("Interactive 5-MCQ Quiz & Revision Flashcards")
    quiz_col, flash_col = st.columns([3, 2])

    with quiz_col:
        st.markdown("#### 5-Question Practice Quiz")
        user_answers = {}
        for idx, q in enumerate(DEMO_QUIZ):
            with st.container(border=True):
                st.markdown(f"**Q{idx + 1}. {q['question']}**")
                st.caption(f"Topic: {q['topic']}")
                user_answers[idx] = st.radio(
                    f"Select answer for Q{idx + 1}",
                    options=q["options"],
                    key=f"demo_quiz_q_{idx}",
                    label_visibility="collapsed",
                )

        if st.button("Submit Quiz", type="primary", use_container_width=True):
            correct = 0
            details = []
            for idx, q in enumerate(DEMO_QUIZ):
                is_correct = user_answers.get(idx) == q["correct_answer"]
                if is_correct:
                    correct += 1
                details.append(
                    {
                        "q_num": idx + 1,
                        "is_correct": is_correct,
                        "correct_answer": q["correct_answer"],
                        "explanation": q["explanation"],
                    }
                )
            st.session_state.quiz_submitted = True
            st.session_state.quiz_result = {
                "correct": correct,
                "total": len(DEMO_QUIZ),
                "pct": round((correct / len(DEMO_QUIZ)) * 100, 1),
                "details": details,
            }

        if st.session_state.quiz_submitted and st.session_state.quiz_result:
            res = st.session_state.quiz_result
            st.divider()
            m1, m2 = st.columns(2)
            m1.metric("Quiz Score", f"{res['correct']} / {res['total']}")
            m2.metric("Accuracy", f"{res['pct']}%")
            for d in res["details"]:
                if d["is_correct"]:
                    st.success(f"Q{d['q_num']}: Correct! — {d['explanation']}")
                else:
                    st.error(
                        f"Q{d['q_num']}: Incorrect. Correct answer: **{d['correct_answer']}**. "
                        f"{d['explanation']}"
                    )

    with flash_col:
        st.markdown("#### Active-Recall Flashcards")
        idx = st.session_state.card_index % len(DEMO_FLASHCARDS)
        card = DEMO_FLASHCARDS[idx]
        with st.container(border=True):
            st.caption(f"Card {idx + 1} of {len(DEMO_FLASHCARDS)} • Topic: {card['topic']}")
            if not st.session_state.card_flipped:
                st.markdown(f"### Front (Question)\n\n{card['front']}")
            else:
                st.markdown(f"### Back (Answer)\n\n{card['back']}")

        c1, c2, c3 = st.columns(3)
        if c1.button("⬅️ Prev", use_container_width=True):
            st.session_state.card_index = (idx - 1) % len(DEMO_FLASHCARDS)
            st.session_state.card_flipped = False
            st.rerun()
        if c2.button("🔄 Flip", use_container_width=True):
            st.session_state.card_flipped = not st.session_state.card_flipped
            st.rerun()
        if c3.button("Next ➡️", use_container_width=True):
            st.session_state.card_index = (idx + 1) % len(DEMO_FLASHCARDS)
            st.session_state.card_flipped = False
            st.rerun()

# ---------------------------------------------------------------------------
# 5. Tab 4 — Progress Dashboard
# ---------------------------------------------------------------------------
with tab_progress:
    st.subheader("Learning Progress & Weak-Topic Analytics")
    df_hist = pd.DataFrame(st.session_state.progress_history)

    col1, col2, col3 = st.columns(3)
    col1.metric("Topics Covered", df_hist["Topic"].nunique())
    col2.metric("Average Quiz Score", f"{round(df_hist['Score'].mean(), 1)}%")
    col3.metric("Quizzes Taken", len(df_hist))

    st.divider()

    weak_df = df_hist[df_hist["Score"] < 70.0]
    if not weak_df.empty:
        weak_lines = "\n".join(
            f"- **{row['Topic']}**: {row['Score']}% accuracy ({row['Wrong']} wrong answers)"
            for _, row in weak_df.iterrows()
        )
        st.warning(f"**Weak Areas Needing Revision (< 70% accuracy):**\n\n{weak_lines}")

    chart_col, table_col = st.columns(2)
    with chart_col:
        st.markdown("#### Topic Accuracy (%)")
        st.bar_chart(df_hist.set_index("Topic")[["Score"]])

    with table_col:
        st.markdown("#### Quiz Session History")
        st.dataframe(df_hist, use_container_width=True, hide_index=True)
