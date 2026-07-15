from pydantic import BaseModel
from datetime import datetime

class TextRequest(BaseModel):
    text: str

class RequestResponse(BaseModel):
    id: int
    operation: str
    input_text: str
    result: str
    created_at: datetime

    model_config = {"from_attributes": True}