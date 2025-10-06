from typing import Optional
from pydantic import BaseModel


class HealthResponse(BaseModel):
    status: str
    version: str = "0.1.0"


class TranslateRequest(BaseModel):
    source_lang: str
    target_lang: str
    text: str


class TranslateResponse(BaseModel):
    translated_text: str
    latency_ms: Optional[int] = None



