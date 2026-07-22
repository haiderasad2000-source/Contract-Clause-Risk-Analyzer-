from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, BackgroundTasks
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from typing import List
import os
from ..database import get_db, ContractAnalysis
from ..models import AnalysisResponse
from ..services.text_extractor import TextExtractor
from ..services.clause_splitter import ClauseSplitter
from ..services.risk_scorer import RiskScorer
from ..services.pdf_annotator import PDFAnnotator

router = APIRouter(prefix="/api/analyze", tags=["contract-analysis"])

scorer = RiskScorer()

@router.post("/", response_model=AnalysisResponse)
async def analyze_contract(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    allowed_extensions = ['.pdf', '.docx', '.txt']
    if not any(file.filename.lower().endswith(ext) for ext in allowed_extensions):
        raise HTTPException(status_code=400, detail="Only PDF, DOCX, TXT allowed")

    content = await file.read()
    text = TextExtractor.extract_from_file(content, file.filename)
    if not text:
        raise HTTPException(status_code=400, detail="Could not extract text from file")

    clauses = ClauseSplitter.split(text)
    if not clauses:
        raise HTTPException(status_code=400, detail="No clauses found in document")

    clause_results = []
    total_risk = 0.0
    for idx, clause_text in enumerate(clauses):
        score_data = scorer.score_clause(clause_text)
        clause_results.append({
            "clause_index": idx,
            "clause_text": clause_text[:1000],
            "risk_score": score_data["risk_score"],
            "risk_level": score_data["risk_level"],
            "best_match": score_data.get("best_match", ""),
            "explanation": score_data.get("explanation", "")
        })
        total_risk += score_data["risk_score"]

    overall_risk = total_risk / len(clauses) if clauses else 0.0

    analysis = ContractAnalysis(
        filename=file.filename,
        clause_count=len(clauses),
        clauses=[c['clause_text'] for c in clause_results],
        clause_risks=clause_results,
        overall_risk_score=overall_risk
    )
    db.add(analysis)
    db.commit()
    db.refresh(analysis)

    pdf_path = PDFAnnotator.generate_annotated_pdf(
        analysis.id,
        clause_results,
        text
    )
    analysis.annotated_pdf_url = f"/api/analyze/{analysis.id}/download-pdf"
    db.commit()

    return AnalysisResponse(
        id=analysis.id,
        filename=analysis.filename,
        clause_count=analysis.clause_count,
        overall_risk_score=analysis.overall_risk_score,
        clauses=clause_results,
        annotated_pdf_url=analysis.annotated_pdf_url,
        created_at=analysis.created_at
    )

@router.get("/", response_model=List[AnalysisResponse])
async def list_analyses(db: Session = Depends(get_db), limit: int = 20):
    analyses = db.query(ContractAnalysis).order_by(ContractAnalysis.created_at.desc()).limit(limit).all()
    return [
        AnalysisResponse(
            id=a.id,
            filename=a.filename,
            clause_count=a.clause_count,
            overall_risk_score=a.overall_risk_score,
            clauses=a.clause_risks or [],
            annotated_pdf_url=a.annotated_pdf_url,
            created_at=a.created_at
        ) for a in analyses
    ]

@router.get("/{analysis_id}/download-pdf")
async def download_pdf(analysis_id: str):
    pdf_path = f"reports/contract_analysis_{analysis_id}.pdf"
    if not os.path.exists(pdf_path):
        raise HTTPException(status_code=404, detail="PDF not found")
    return FileResponse(
        pdf_path,
        media_type="application/pdf",
        filename=f"Contract_Analysis_{analysis_id[:8]}.pdf"
    )
