from pydantic import BaseModel
from typing import List

class NormalizeIn(BaseModel):
    text: str

class BatchIn(BaseModel):
    texts: List[str]