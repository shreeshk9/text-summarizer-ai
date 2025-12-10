from pydantic import BaseModel, Field
from typing import Optional

class SummarizeRequest(BaseModel):
    text: str = Field(..., min_length=50, max_length=10000)
    length: str = Field(default="medium", pattern="^(short|medium|long)$")
    format: str = Field(default="paragraph", pattern="^(paragraph|bullets)$")

class HumanizeRequest(BaseModel):
    text: str = Field(..., min_length=10, max_length=5000)

class TextResponse(BaseModel):
    original_text: str
    processed_text: str
    word_count: int
    processing_time: float