from fastapi import APIRouter
from models.request_model import GenerateRequest
from services.prompt_service import build_prompt
from services.llm_service import generate_text
from services.retrieval_service import retrieve_context

router = APIRouter()

@router.post("/generate")
def generate(req: GenerateRequest):
    context = retrieve_context(req.input_text)
    prompt = build_prompt(req.input_text, context, req.document_type)
    output = generate_text(prompt)

    return {"result": output}