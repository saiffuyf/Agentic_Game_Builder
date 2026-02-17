from pydantic import BaseModel
from typing import List, Optional


class GameRequest(BaseModel):
    idea: str


class ClarificationResponse(BaseModel):
    needs_clarification: bool
    questions: Optional[List[str]] = None


class GameSpec(BaseModel):
    title: str
    objective: str
    controls: List[str]
    mechanics: List[str]
    win_condition: str
    lose_condition: str
