"""
API router for document management, analysis, and Q&A endpoints.

Provides endpoints for uploading legal contracts, analyzing them for
clause extraction and risk scoring, performing RAG-based Q&A, and
accessing demo mode functionality without an API key.
"""

import os
import sys
import uuid
import shutil
from datetime import datetime
from typing import List

from fastapi import APIRouter, UploadFile, HTTPException

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from models import (
    DocumentInfo, AnalysisResult, Clause, RiskLevel,
    QueryRequest, QueryResponse, ApiKeyRequest
)
from demo_data import (
    get_demo_analysis, get_demo_document, get_demo_qa_responses,
    find_best_demo_response, DEMO_CONTRACT_TEXT
)
from services.document_parser import DocumentParser
from services.clause_extractor import ClauseExtractor
from services.risk_scorer import RiskScorer
from services.qa_engine import QAEngine


router = APIRouter()

# In-memory storage
documents = {}      # doc_id -> {"info": DocumentInfo, "text": str, "file_path": str}
analyses = {}       # doc_id -> AnalysisResult
api_key_store = {"key": os.getenv("OPENAI_API_KEY")}
qa_engine_instance = None

# Upload directory
UPLOAD_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "uploads")


def _get_qa_engine() -> QAEngine:
    """
    Get or create the QA engine singleton.
    
    Returns:
        QAEngine: Initialized QA engine instance.
        
    Raises:
        HTTPException: If no API key has been set.
    """
    global qa_engine_instance
    if api_key_store["key"] is None:
        raise HTTPException(
            status_code=400,
            detail="API key not set. Please configure your OpenAI API key first."
        )
    if qa_engine_instance is None:
        qa_engine_instance = QAEngine(api_key=api_key_store["key"])
    return qa_engine_instance


@router.post("/api/upload")
async def upload_document(file: UploadFile):
    """
    Upload a legal contract document for analysis.
    
    Accepts PDF, DOCX, and TXT files. The file is saved to the uploads
    directory, parsed for text content, and stored in memory for
    subsequent analysis.
    
    Args:
        file: The uploaded file (PDF, DOCX, or TXT).
        
    Returns:
        DocumentInfo: Metadata about the uploaded document.
        
    Raises:
        HTTPException: If the file type is unsupported or parsing fails.
    """
    # Validate file type
    filename = file.filename or "unknown"
    file_ext = filename.rsplit(".", 1)[-1].lower() if "." in filename else ""
    
    if file_ext not in ("pdf", "docx", "txt"):
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported file type: '{file_ext}'. Supported types: pdf, docx, txt"
        )
    
    # Ensure upload directory exists
    os.makedirs(UPLOAD_DIR, exist_ok=True)
    
    # Generate unique document ID and save file
    doc_id = str(uuid.uuid4())
    safe_filename = f"{doc_id}_{filename}"
    file_path = os.path.join(UPLOAD_DIR, safe_filename)
    
    try:
        # Save uploaded file
        with open(file_path, "wb") as buffer:
            content = await file.read()
            buffer.write(content)
        
        file_size = os.path.getsize(file_path)
        
        # Parse the document
        parser = DocumentParser()
        parse_result = parser.parse(file_path, file_ext)
        
        # Create document info
        doc_info = DocumentInfo(
            id=doc_id,
            filename=filename,
            file_type=file_ext,
            size_bytes=file_size,
            uploaded_at=datetime.utcnow().isoformat() + "Z",
            analyzed=False,
            page_count=parse_result.get("pages")
        )
        
        # Store in memory
        documents[doc_id] = {
            "info": doc_info,
            "text": parse_result["text"],
            "file_path": file_path
        }
        
        return doc_info
        
    except Exception as e:
        # Clean up file on failure
        if os.path.exists(file_path):
            os.remove(file_path)
        raise HTTPException(
            status_code=500,
            detail=f"Failed to process uploaded file: {str(e)}"
        )


@router.get("/api/documents")
async def list_documents():
    """
    List all uploaded documents.
    
    Returns:
        List[DocumentInfo]: List of all uploaded document metadata.
    """
    doc_list = []
    for doc_id, doc_data in documents.items():
        info = doc_data["info"]
        # Update analyzed status if analysis exists
        if doc_id in analyses:
            info.analyzed = True
        doc_list.append(info)
    return doc_list


@router.get("/api/documents/{doc_id}")
async def get_document(doc_id: str):
    """
    Get details for a specific document, including analysis if available.
    
    Args:
        doc_id: The unique document identifier.
        
    Returns:
        dict: Document info and analysis result (if analyzed).
        
    Raises:
        HTTPException: If the document is not found.
    """
    if doc_id not in documents:
        raise HTTPException(status_code=404, detail="Document not found")
    
    result = {"document": documents[doc_id]["info"]}
    
    if doc_id in analyses:
        result["analysis"] = analyses[doc_id]
        result["document"].analyzed = True
    
    return result


@router.post("/api/analyze/{doc_id}")
async def analyze_document(doc_id: str):
    """
    Analyze a document for clause extraction and risk scoring.
    
    Extracts individual clauses using GPT-4, scores each clause for risk,
    and generates an overall risk assessment. Requires an OpenAI API key.
    
    Args:
        doc_id: The unique document identifier.
        
    Returns:
        AnalysisResult: Complete analysis with clauses, risk scores, and summary.
        
    Raises:
        HTTPException: If API key is not set, document not found, or analysis fails.
    """
    # Check API key
    if api_key_store["key"] is None:
        raise HTTPException(
            status_code=400,
            detail="API key not set. Please configure your OpenAI API key in Settings."
        )
    
    # Check document exists
    if doc_id not in documents:
        raise HTTPException(status_code=404, detail="Document not found")
    
    doc_data = documents[doc_id]
    text = doc_data["text"]
    
    if not text or not text.strip():
        raise HTTPException(
            status_code=400,
            detail="Document contains no extractable text."
        )
    
    try:
        # Extract clauses
        extractor = ClauseExtractor(api_key=api_key_store["key"])
        raw_clauses = extractor.extract_clauses(text)
        
        # Score risks
        scorer = RiskScorer(api_key=api_key_store["key"])
        scored_clauses = scorer.score_all(raw_clauses)
        
        # Build Clause objects
        clauses = []
        for i, sc in enumerate(scored_clauses):
            clause = Clause(
                id=f"clause-{i+1:03d}",
                text=sc["text"],
                category=sc["category"],
                confidence=sc.get("confidence", 0.5),
                risk_score=sc["risk_score"],
                risk_level=RiskLevel(sc["risk_level"]),
                risk_justification=sc["risk_justification"]
            )
            clauses.append(clause)
        
        # Calculate overall risk
        if clauses:
            overall_score = round(
                sum(c.risk_score for c in clauses) / len(clauses), 1
            )
        else:
            overall_score = 0.0
        
        # Determine overall risk level
        if overall_score <= 3:
            overall_level = RiskLevel.LOW
        elif overall_score <= 5:
            overall_level = RiskLevel.MEDIUM
        elif overall_score <= 7:
            overall_level = RiskLevel.HIGH
        else:
            overall_level = RiskLevel.CRITICAL
        
        # Build summary
        high_risk = [c for c in clauses if c.risk_level in (RiskLevel.HIGH, RiskLevel.CRITICAL)]
        summary_parts = [
            f"Analysis of '{doc_data['info'].filename}' identified {len(clauses)} clauses "
            f"with an overall {overall_level.value} risk profile (score: {overall_score}/10)."
        ]
        if high_risk:
            summary_parts.append(
                f" {len(high_risk)} clause(s) require immediate attention: "
                + ", ".join(f"{c.category} ({c.risk_level.value})" for c in high_risk)
                + "."
            )
        summary = "".join(summary_parts)
        
        # Create analysis result
        analysis = AnalysisResult(
            doc_id=doc_id,
            filename=doc_data["info"].filename,
            total_clauses=len(clauses),
            overall_risk_score=overall_score,
            overall_risk_level=overall_level,
            clauses=clauses,
            analyzed_at=datetime.utcnow().isoformat() + "Z",
            summary=summary
        )
        
        # Store analysis
        analyses[doc_id] = analysis
        documents[doc_id]["info"].analyzed = True
        
        # Index document for Q&A
        try:
            qa_engine = _get_qa_engine()
            qa_engine.index_document(doc_id, text)
        except Exception:
            pass  # Q&A indexing failure shouldn't block analysis
        
        return analysis
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Analysis failed: {str(e)}"
        )


@router.post("/api/query")
async def query_documents(request: QueryRequest):
    """
    Perform RAG-based Q&A on analyzed documents.
    
    In demo mode (when querying the demo document), uses pre-built responses.
    Otherwise, uses the QA engine with ChromaDB retrieval and GPT-4 generation.
    
    Args:
        request: Query request with question and optional doc_id.
        
    Returns:
        QueryResponse: Answer with sources and confidence level.
        
    Raises:
        HTTPException: If query fails or no documents are available.
    """
    question = request.question
    doc_id = request.doc_id
    
    # Handle demo document queries
    if doc_id == "demo-contract-001" or (doc_id is None and not analyses):
        response = find_best_demo_response(question)
        return QueryResponse(
            answer=response["answer"],
            sources=response["sources"],
            confidence=response["confidence"]
        )
    
    # Check if API key is set for non-demo queries
    if api_key_store["key"] is None:
        raise HTTPException(
            status_code=400,
            detail="API key not set. Please configure your OpenAI API key for Q&A on uploaded documents."
        )
    
    try:
        qa_engine = _get_qa_engine()
        result = qa_engine.query(question=question, doc_id=doc_id)
        
        return QueryResponse(
            answer=result["answer"],
            sources=result["sources"],
            confidence=result["confidence"]
        )
        
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Query failed: {str(e)}"
        )


@router.get("/api/demo")
async def load_demo():
    """
    Load demo analysis data for demonstration purposes.
    
    Returns pre-built realistic analysis results for a software services
    agreement. This endpoint works without any API key and is designed
    to showcase the application's full functionality.
    
    Returns:
        dict: Contains document info, analysis result, and contract text.
    """
    demo_doc = get_demo_document()
    demo_analysis = get_demo_analysis()
    
    # Store demo data in memory so other endpoints can reference it
    documents["demo-contract-001"] = {
        "info": demo_doc,
        "text": DEMO_CONTRACT_TEXT,
        "file_path": None
    }
    analyses["demo-contract-001"] = demo_analysis
    
    return {
        "document": demo_doc,
        "analysis": demo_analysis,
        "contract_text": DEMO_CONTRACT_TEXT
    }


@router.post("/api/settings/api-key")
async def set_api_key(request: ApiKeyRequest):
    """
    Set the OpenAI API key for GPT-4 powered features.
    
    The key is stored in memory only and is not persisted to disk.
    Setting a new key will reset the QA engine to use the new key.
    
    Args:
        request: Request containing the API key string.
        
    Returns:
        dict: Confirmation message and status.
    """
    global qa_engine_instance
    
    if not request.api_key or not request.api_key.strip():
        raise HTTPException(
            status_code=400,
            detail="API key cannot be empty."
        )
    
    api_key_store["key"] = request.api_key.strip()
    qa_engine_instance = None  # Reset QA engine to use new key
    
    return {
        "message": "API key configured successfully",
        "status": "active"
    }


@router.get("/api/settings/api-key/status")
async def get_api_key_status():
    """
    Check whether an OpenAI API key has been configured.
    
    Returns:
        dict: Status indicating whether a key is set, with masked preview.
    """
    key = api_key_store.get("key")
    if key:
        # Show only last 4 characters for security
        masked = "sk-..." + key[-4:]
        return {
            "configured": True,
            "masked_key": masked
        }
    return {
        "configured": False,
        "masked_key": None
    }
