from pydantic import BaseModel
from typing import List, Any

class AskRequest(BaseModel):
    question: str
    scope: dict | None = None

class AskResponse(BaseModel):
    answer: str
    sources: List[str]
    data_preview: Any | None = None
