"""
Pydantic models for the Contract Clause Analyzer & Risk Scorer.

Defines all request/response schemas, enumerations for risk levels
and clause categories, and data transfer objects used across the application.
"""

from pydantic import BaseModel
from typing import List, Optional
from enum import Enum
import uuid
from datetime import datetime


class RiskLevel(str, Enum):
    """Enumeration of possible risk severity levels for contract clauses."""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class ClauseCategory(str, Enum):
    """Enumeration of recognized contract clause categories."""
    INDEMNIFICATION = "Indemnification"
    LIABILITY = "Limitation of Liability"
    TERMINATION = "Termination"
    IP_ASSIGNMENT = "IP Assignment"
    CONFIDENTIALITY = "Confidentiality"
    FORCE_MAJEURE = "Force Majeure"
    PAYMENT = "Payment Terms"
    WARRANTY = "Warranty"
    NON_COMPETE = "Non-Compete"
    DATA_PROTECTION = "Data Protection"
    GOVERNING_LAW = "Governing Law"
    DISPUTE_RESOLUTION = "Dispute Resolution"
    OTHER = "Other"


class Clause(BaseModel):
    """Represents a single extracted clause from a contract document."""
    id: str
    text: str
    category: str
    confidence: float
    risk_score: int  # 1-10
    risk_level: RiskLevel
    risk_justification: str


class AnalysisResult(BaseModel):
    """Complete analysis result for a contract document."""
    doc_id: str
    filename: str
    total_clauses: int
    overall_risk_score: float
    overall_risk_level: RiskLevel
    clauses: List[Clause]
    analyzed_at: str
    summary: str


class DocumentInfo(BaseModel):
    """Metadata information about an uploaded document."""
    id: str
    filename: str
    file_type: str
    size_bytes: int
    uploaded_at: str
    analyzed: bool
    page_count: Optional[int] = None


class QueryRequest(BaseModel):
    """Request payload for RAG-based Q&A queries."""
    question: str
    doc_id: Optional[str] = None


class QueryResponse(BaseModel):
    """Response payload for RAG-based Q&A queries."""
    answer: str
    sources: List[dict]
    confidence: str


class ApiKeyRequest(BaseModel):
    """Request payload for setting the OpenAI API key."""
    api_key: str
