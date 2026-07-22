# 📄 Contract Clause Risk Analyzer

> Upload a contract (PDF, DOCX, or TXT), get a **per‑clause risk assessment**, and download an **annotated PDF report** highlighting risky deviations from standard (low‑risk) clauses.  
> Built to "translate legal concepts into technical requirements" and "draft technical documentation and guidelines for legal compliance."

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115-green.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.35-red.svg)
![Sentence-Transformers](https://img.shields.io/badge/Sentence--Transformers-all--MiniLM--L6--v2-yellow.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

---

## 🎯 Why This Project

- **Automated contract review** – no more manual clause‑by‑clause reading.  
- **Explainable risk scoring** – each clause is compared to a curated benchmark of low‑risk clauses using semantic similarity.  
- **Visual output** – an annotated PDF with color‑coded highlights (🔴 high, 🟡 medium, 🟢 low risk).  
- **Offline‑capable** – uses `sentence-transformers` embeddings with a mock fallback for quick demos.  
- **Production‑ready** – FastAPI backend, Streamlit frontend, and SQLite storage.

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| **📤 Upload** | Supports PDF, DOCX, and TXT files |
| **🧩 Clause Splitting** | Automatically splits contract into clauses using section numbers, article markers, or paragraph breaks |
| **📊 Risk Scoring** | Compares each clause against a benchmark of 10 standard clauses (Indemnity, Liability, Confidentiality, etc.) |
| **🔢 Risk Level** | Returns `high`, `medium`, or `low` with a score (0–1) based on similarity distance |
| **📝 Explanation** | Provides reasoning for the risk level and suggests revisions |
| **📄 Annotated PDF** | ReportLab‑generated PDF with a summary table and each clause displayed with risk colour and explanation |
| **📜 History** | All analyses stored for later viewing and PDF download |
| **🔌 Extensible** | Easily add your own benchmark clauses or adjust risk thresholds |

---

## 🧠 Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                      Frontend (Streamlit)                  │
│  ┌─────────────┐  ┌─────────────┐  ┌────────────────────┐  │
│  │ Upload      │  │ Results     │  │ PDF Download       │  │
│  │ Contract    │  │ (Clause     │  │ & History          │  │
│  │             │  │  table)     │  │                    │  │
│  └─────────────┘  └─────────────┘  └────────────────────┘  │
└────────────────────────────┬─────────────────────────────────┘
                             │ HTTP
                             ▼
┌─────────────────────────────────────────────────────────────┐
│                     Backend (FastAPI)                      │
│  ┌─────────────────────────────────────────────────────┐    │
│  │                  API Routers                        │    │
│  │   /api/analyze (upload, list, download PDF)        │    │
│  └────────────────────┬────────────────────────────────┘    │
│                       │                                      │
│  ┌────────────────────▼────────────────────────────────┐   │
│  │              Services Layer                         │   │
│  │  ┌─────────────┐ ┌──────────────┐ ┌─────────────┐  │   │
│  │  │TextExtractor│ │ClauseSplitter│ │RiskScorer   │  │   │
│  │  │(PDF/DOCX/   │ │ (Regex)      │ │(Embeddings +│  │   │
│  │  │ TXT)        │ │              │ │ similarity) │  │   │
│  │  └─────────────┘ └──────────────┘ └─────────────┘  │   │
│  │  ┌─────────────┐ ┌──────────────┐ ┌─────────────┐  │   │
│  │  │Standard     │ │Embedding     │ │PDFAnnotator │  │   │
│  │  │Clauses DB   │ │Engine        │ │(ReportLab)  │  │   │
│  │  └─────────────┘ └──────────────┘ └─────────────┘  │   │
│  └─────────────────────────────────────────────────────┘   │
│                       │                                    │
│  ┌────────────────────▼────────────────────────────────┐  │
│  │              Database (SQLite / Postgres)           │  │
│  │   - ContractAnalysis (clauses, risks, scores, PDF)  │  │
│  └─────────────────────────────────────────────────────┘  │
└────────────────────────────────────────────────────────────┘
```

---

## 🛠 Tech Stack

- **Backend**: FastAPI, SQLAlchemy, Pydantic  
- **Text Extraction**: PyPDF2, python‑docx  
- **Clause Splitting**: Regular expressions (article/section numbers, paragraphs)  
- **Embeddings & Similarity**: `sentence-transformers` (all‑MiniLM‑L6‑v2) or mock fallback  
- **PDF Generation**: ReportLab with custom risk styles  
- **Frontend**: Streamlit, Pandas, Requests  
- **Database**: SQLite (default), can be switched to PostgreSQL  
- **Containerisation**: Docker & Docker Compose  

---

## 🚀 Quick Start (Local)

### Prerequisites
- Python 3.10+
- (Optional) Docker & Docker Compose

### 1. Clone the repository
```bash
git clone https://github.com/haiderasad2000-source/haiderasad2000-source/Contract-Clause-Risk-Analyzer-.git
cd haiderasad2000-source/Contract-Clause-Risk-Analyzer-
```

### 2. Set up environment variables
Copy the example environment file:
```bash
cp backend/.env.example backend/.env
```
(Optionally set `USE_MOCK_EMBEDDINGS=true` to avoid downloading the model.)

### 3. Run with the quick‑start script (Unix)
```bash
chmod +x run.sh
./run.sh
```
This will:
- Install Python dependencies
- Launch the FastAPI backend (port 8000)
- Launch the Streamlit frontend (port 8501)

### 4. Access the dashboard
Open your browser at [http://localhost:8501](http://localhost:8501)

> **Note**: The first run may download the `all-MiniLM-L6-v2` model (~90 MB) if `USE_MOCK_EMBEDDINGS=false`.

---

## 🐳 Run with Docker

```bash
docker-compose up --build
```
This spins up both backend and frontend services.

---

## ⚙️ Configuration

Environment variables in `backend/.env`:

| Variable | Description |
|----------|-------------|
| `DATABASE_URL` | SQLAlchemy database URL (default: SQLite) |
| `USE_MOCK_EMBEDDINGS` | If `true`, uses random vectors (fast, no model download); if `false`, loads sentence‑transformers |

---

## 📡 API Endpoints

### `POST /api/analyze`
Upload a contract and run the analysis.

**Form data**: `file` (multipart, PDF/DOCX/TXT)

**Response**: `AnalysisResponse` with `id`, `clause_count`, `overall_risk_score`, `clauses` (list with details), and `annotated_pdf_url`.

---

### `GET /api/analyze`
List all analyses.

**Query parameters**: `limit` (default 20)

**Response**: List of `AnalysisResponse`.

---

### `GET /api/analyze/{analysis_id}/download-pdf`
Download the annotated PDF report.

---

## 📊 Frontend Dashboard

The Streamlit UI provides:

- **Upload** – file picker for PDF, DOCX, or TXT.  
- **Results** – overall risk score, risk distribution (high/medium/low counts), and a table of every clause with its risk level, score, best‑match clause, and explanation.  
- **Download** – one‑click download of the annotated PDF.  
- **History** – sidebar with previous analyses and quick PDF download.

---

## 🧪 Example Test

Upload a contract containing a non‑standard indemnity clause like:

> "Party A shall indemnify Party B for all losses, including indirect and consequential damages, with no limitation."

**Expected output**:
- **Risk Level**: 🔴 **High** (similarity to standard indemnity clause is low).  
- **Explanation**: "Clause deviates from standard Indemnity clause (similarity: 0.45). Consider revising to align with industry standards."  
- **Annotated PDF**: Clause highlighted in pink/red with the reasoning.

---

## 🔌 Extending the System

- **Add custom benchmark clauses** – edit `standard_clauses.py` with your own low‑risk clauses.  
- **Adjust risk thresholds** – modify `risk_thresholds` in `risk_scorer.py`.  
- **Support more file formats** – extend `TextExtractor`.  
- **Improve clause splitting** – refine the regex patterns.  
- **Use a different embedding model** – change the model name in `embedding_engine.py`.  
- **Integrate with contract databases** – automatically pull benchmark clauses from EDGAR or other sources.

---

## 🤝 Contributing

Contributions are welcome! Please open an issue or pull request for new features, bug fixes, or improvements.

---

## 📄 License

This project is licensed under the MIT License – see the [LICENSE](LICENSE) file for details.

---

## 📬 Contact & Support

Built by [ASAD HAIDER](https://github.com/haiderasad2000-source) – feel free to reach out for questions or collaborations.

---

**Analyse your contracts with confidence!** ⚖️
