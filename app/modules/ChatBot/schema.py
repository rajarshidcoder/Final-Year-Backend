from typing import List, Optional

from pydantic import BaseModel


class ChatRequest(BaseModel):
    chat_id: str | None = None
    message: str
    course: str | None = None


class Question(BaseModel):
    id: int
    text: str
    options: List[str]


class QuestionnaireResponse(BaseModel):
    questions: List[Question]


class AnswerItem(BaseModel):
    question_id: int
    selected: str


class AnswerRequest(BaseModel):
    answers: List[AnswerItem]


class AnswerResultItem(BaseModel):
    question_id: int
    selected: str
    valid: bool
    error: Optional[str] = None


class AnswerResponse(BaseModel):
    valid: bool
    results: List[AnswerResultItem]
    errors: Optional[dict] = None

