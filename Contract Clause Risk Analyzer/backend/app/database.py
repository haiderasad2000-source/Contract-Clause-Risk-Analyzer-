from sqlalchemy import create_engine, Column, String, DateTime, JSON, Float, Text, Integer
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime
import uuid
from .config import settings

Base = declarative_base()

class ContractAnalysis(Base):
    __tablename__ = "contract_analyses"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    filename = Column(String(200), nullable=False)
    clause_count = Column(Integer, default=0)
    clauses = Column(JSON, nullable=True)
    clause_risks = Column(JSON, nullable=True)
    overall_risk_score = Column(Float, nullable=True)
    annotated_pdf_url = Column(String(500), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

engine = create_engine(settings.database_url, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)

Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
