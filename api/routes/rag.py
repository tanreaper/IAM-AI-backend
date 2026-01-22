"""RAG (Retrieval Augmented Generation) API endpoints."""

from fastapi import APIRouter, Depends, HTTPException
from typing import List, Dict, Any

from api.dependencies import get_knowledge_base
from api.schemas.rag_schemas import RAGSearchRequest, RAGIndexRequest

router = APIRouter()


@router.post("/search")
async def search_knowledge_base(
    request: RAGSearchRequest,
    knowledge_base=Depends(get_knowledge_base)
) -> List[Dict[str, Any]]:
    """Search the knowledge base."""
    try:
        results = knowledge_base.search(
            query=request.query,
            collections=request.collections,
            top_k=request.top_k,
            filters=request.filters
        )
        return results
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/index")
async def index_document(
    request: RAGIndexRequest,
    knowledge_base=Depends(get_knowledge_base)
) -> Dict[str, str]:
    """Index a new document into the knowledge base."""
    try:
        if request.document_type == "entitlement":
            knowledge_base.index_entitlement(request.document)
        elif request.document_type == "decision":
            knowledge_base.index_decision(request.document)
        elif request.document_type == "role":
            knowledge_base.index_role(request.document)
        elif request.document_type == "policy":
            knowledge_base.index_policy(request.document)
        else:
            raise ValueError(f"Unknown document type: {request.document_type}")

        return {"status": "success", "message": f"Document indexed as {request.document_type}"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))