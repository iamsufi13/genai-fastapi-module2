from fastapi import APIRouter, Request
from pydantic import BaseModel
from app.core.settings import settings
from app.services.hf_client import generate_text, generate_text_Support_Chat, read_tokens
from app.core.logger import logger
from app.core.rate_limiter import rate_limiter
from datetime import datetime
from app.services.vector_store import add_document, search_documents

from pydantic import BaseModel

router = APIRouter()
class VectorAddRequest(BaseModel):
    text: str


class VectorSearchRequest(BaseModel):
    query: str

class PromptRequest(BaseModel):
    prompt: str

@router.post("/generate")
def generate(request: Request, body: PromptRequest):
    rate_limiter(request) 
    logger.info("Generate endpoint called")
    response = generate_text(body.prompt)
    return {"response": response}

@router.post("/generate-customer-support")
def generate(request: Request, body: PromptRequest):
    rate_limiter(request) 
    logger.info("Generate Customer Support endpoint called")
    response = generate_text_Support_Chat(body.prompt)
    return {"response": response}

@router.get("/tokens")
def token_status():
    data = read_tokens()
    remaining = settings.MAX_TOKENS - data["used_tokens"]
    return {
        "used_tokens": data["used_tokens"],
        "remaining_tokens": remaining
    }



@router.get("/health")
def health_check():
    return {
        "status": "ok",
        "service": "GenAi Module1 Test",
        "timestamp": datetime.utcnow().isoformat()
    }


from fastapi import UploadFile, File

from app.services.image_to_text_local import image_to_text

@router.post("/image-to-text")
async def image_to_text_api(file: UploadFile = File(...)):
    image_bytes = await file.read()
    caption = image_to_text(image_bytes)
    return {"description": caption}

@router.post("/vector/add")
def add_to_vector_db(body: VectorAddRequest):
    add_document(body.text)
    return {"message": "Document added to vector database"}


@router.post("/vector/search")
def search_vector_db(body: VectorSearchRequest):
    results = search_documents(body.query)
    return {"results": results}

