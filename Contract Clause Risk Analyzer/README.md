# Contract Clause Risk Analyzer

Upload a contract, get per-clause risk scores, and download an annotated PDF report highlighting deviations from standard clauses.

## Why This Project

- **Automated Risk Assessment** — compare each clause against a benchmark of standard (low-risk) clauses
- **Explainable** — provides similarity scores, risk levels (high/medium/low), and reasoning
- **Visual Output** — annotated PDF with color-coded risk highlights
- **Works Offline** — uses sentence-transformers embeddings (mock mode available)

## Quick Start

```bash
git clone https://github.com/haiderasad2000-source/Contract-Clause-Risk-Analyzer-
cd Contract-Clause-Risk-Analyzer-
./run.sh
```

Open http://localhost:8501

## Architecture

- **Text Extraction**: PyPDF2, python-docx
- **Clause Splitting**: Regex on article/section numbers, paragraph breaks
- **Embedding & Similarity**: sentence-transformers (all-MiniLM-L6-v2) or mock
- **Risk Scoring**: Based on similarity to curated standard clauses
- **PDF Generation**: Reportlab with color-coded styles

## Configuration

Create `.env`:

```
USE_MOCK_EMBEDDINGS=true   # false to use real embeddings
```

## API Endpoints

| Method | Path | Description |
|--------|------|-------------|
| POST | `/api/analyze/` | Upload and analyze a contract |
| GET | `/api/analyze/` | List previous analyses |
| GET | `/api/analyze/{id}/download-pdf` | Download annotated PDF |

## Future Improvements

- User-defined benchmark clauses (upload custom standard set)
- Integration with larger legal databases (e.g., EDGAR)
- NLP for identifying specific risk types (indemnity, liability, etc.)
