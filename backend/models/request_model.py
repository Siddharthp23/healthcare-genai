from pydantic import BaseModel

class GenerateRequest(BaseModel):
    input_text: str
    document_type: str