from fastapi import APIRouter, HTTPException
from app.services.summary import generate_summary

router = APIRouter()

@router.post("/summaries")
def create_summary(data: dict):

    text = data.get("text")

    if not text or not text.strip():
        raise HTTPException(status_code=400, detail="Text is required for summarization.")

    saved_summary = generate_summary(text)
    
    return {
        "success": True,
        "data": saved_summary
    }