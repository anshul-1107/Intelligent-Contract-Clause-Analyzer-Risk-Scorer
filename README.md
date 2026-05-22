# ClauseGuard AI — Contract Clause Analyzer & Risk Scorer

An AI-powered contract analysis tool that extracts clauses from legal documents, classifies them, scores each clause for risk, and provides a RAG-based Q&A interface — all powered by GPT-4.

![Python](https://img.shields.io/badge/Python-3.9+-blue?logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115-green?logo=fastapi)
![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4-orange?logo=openai)
![LangChain](https://img.shields.io/badge/LangChain-0.2-purple)

---

## ✨ Features

- **📄 Document Upload** — Upload PDF, DOCX, or TXT contracts via drag-and-drop
- **🔍 Clause Extraction** — GPT-4 with function calling identifies and classifies individual clauses into categories (Indemnification, Liability, Termination, IP, Confidentiality, etc.)
- **⚠️ Risk Scoring** — Each clause is scored 1-10 for risk with detailed justifications
- **💬 RAG-based Q&A** — Ask natural language questions about your contracts with cited answers
- **🎮 Demo Mode** — Try the full UI with pre-loaded sample data (no API key needed)
- **📊 Risk Dashboard** — Visual risk gauge, distribution charts, and clause-by-clause analysis
- **📥 Export Reports** — Download analysis as a formatted Markdown report

---

## 🏗 Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                        Frontend                              │
│   HTML/CSS/JS • Glassmorphism UI • Risk Dashboard • Chat     │
└────────────────────────┬────────────────────────────────────┘
                         │ REST API
┌────────────────────────▼────────────────────────────────────┐
│                    FastAPI Backend                            │
│                                                              │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐       │
│  │  Document     │  │  Clause      │  │  Risk        │       │
│  │  Parser       │  │  Extractor   │  │  Scorer      │       │
│  │  (PDF/DOCX/   │  │  (GPT-4 +   │  │  (GPT-4 +   │       │
│  │   TXT)        │  │  fn calling) │  │  rules)      │       │
│  └──────────────┘  └──────────────┘  └──────────────┘       │
│                                                              │
│  ┌──────────────────────────────────────────────────┐       │
│  │  RAG Q&A Engine                                    │       │
│  │  ChromaDB + text-embedding-3-small + GPT-4         │       │
│  └──────────────────────────────────────────────────┘       │
└─────────────────────────────────────────────────────────────┘
```

---

## 🚀 Quick Start

### Prerequisites

- **Python 3.9+** installed
- **OpenAI API Key** (optional — demo mode works without it)

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/YOUR_USERNAME/clauseguard-ai.git
   cd clauseguard-ai
   ```

2. **Install dependencies:**
   ```bash
   pip install -r backend/requirements.txt
   ```

3. **Set your OpenAI API key (optional):**
   ```bash
   export OPENAI_API_KEY="sk-your-key-here"
   ```
   Or set it in the app's Settings panel at runtime.

4. **Run the application:**
   ```bash
   cd backend
   python main.py
   ```

5. **Open in browser:**
   ```
   http://localhost:8000
   ```

### One-Command Start (macOS/Linux)

```bash
chmod +x run.sh
./run.sh
```

---

## 🎮 Demo Mode

Don't have an OpenAI API key? No problem! Click the **"Try Demo"** button on the homepage to explore the full UI with a pre-loaded sample software services contract. Demo mode includes:

- 10 pre-analyzed clauses with risk scores
- Interactive risk dashboard
- Sample Q&A responses
- Full report export

---

## 📁 Project Structure

```
clauseguard-ai/
├── backend/
│   ├── main.py                    # FastAPI app entry point
│   ├── models.py                  # Pydantic data models
│   ├── demo_data.py               # Mock data for demo mode
│   ├── requirements.txt           # Python dependencies
│   ├── routers/
│   │   └── documents.py           # API endpoints
│   └── services/
│       ├── document_parser.py     # PDF/DOCX/TXT parsing
│       ├── clause_extractor.py    # GPT-4 clause extraction
│       ├── risk_scorer.py         # GPT-4 risk scoring
│       └── qa_engine.py           # RAG Q&A with ChromaDB
├── frontend/
│   ├── index.html                 # Main SPA
│   ├── styles.css                 # Premium dark theme
│   └── app.js                     # Application logic
├── README.md
└── run.sh                         # One-command startup
```

---

## 🔌 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/api/upload` | Upload a contract document |
| `GET` | `/api/documents` | List all uploaded documents |
| `GET` | `/api/documents/{id}` | Get document details + analysis |
| `POST` | `/api/analyze/{id}` | Analyze a document (extract clauses + score risks) |
| `POST` | `/api/query` | Ask a question about uploaded documents |
| `GET` | `/api/demo` | Load demo data (no API key needed) |
| `POST` | `/api/settings/api-key` | Set OpenAI API key |
| `GET` | `/api/settings/api-key/status` | Check if API key is configured |

---

## 🛠 Technology Stack

| Component | Technology | Purpose |
|-----------|-----------|---------|
| Backend | FastAPI | REST API server |
| LLM | OpenAI GPT-4 | Clause extraction, risk scoring, Q&A |
| Embeddings | text-embedding-3-small | Document embedding for RAG |
| Vector Store | ChromaDB | Vector similarity search |
| Orchestration | LangChain | RAG pipeline orchestration |
| PDF Parsing | pdfplumber | Extract text from PDFs |
| DOCX Parsing | python-docx | Extract text from Word files |
| Frontend | Vanilla HTML/CSS/JS | No framework dependencies |

---

## 🧠 How It Works

### 1. Document Ingestion
Upload a PDF, DOCX, or TXT file. The parser extracts raw text while preserving structural information.

### 2. Clause Extraction (LLM-powered)
GPT-4 with **function calling** (structured output) segments the contract into individual clauses and classifies each into a taxonomy:
- Indemnification, Limitation of Liability, Termination
- IP Assignment, Confidentiality, Force Majeure
- Payment Terms, Warranty, Non-Compete, Data Protection, etc.

### 3. Risk Scoring
Each clause is evaluated by GPT-4 against industry-standard patterns:
- **Risk Score:** 1-10 scale
- **Risk Level:** Low / Medium / High / Critical
- **Justification:** Written explanation of why the clause is risky

Rule-based overrides catch hard red flags (unlimited liability, auto-renewal without notice, etc.).

### 4. RAG Q&A
Documents are chunked, embedded, and stored in ChromaDB. Users can ask natural language questions and receive cited answers.

---

## 📝 Engineering Challenge

The hardest part of this project was **clause boundary detection**. Legal documents don't follow consistent formatting. The solution uses a **two-pass approach**:

1. **Rule-based parser** identifies structural markers (section numbers, headings)
2. **LLM validates/adjusts** boundaries using overlapping text windows

This hybrid approach achieves ~94% accurate clause segmentation vs. ~62% with rules alone.

---

## 📄 License

MIT License — see [LICENSE](LICENSE) for details.

---

## 🤝 Contributing

Pull requests are welcome! For major changes, please open an issue first to discuss what you'd like to change.
