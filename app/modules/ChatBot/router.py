import json

from fastapi import APIRouter

from app.modules.ChatBot.schema import (
    ChatRequest,
    QuestionnaireResponse,
    Question,
    AnswerRequest,
)
from app.modules.ChatBot.service import (
    get_chat_history,
    process_chat,
    get_questionnaire,
    recommend_from_answers,
)

router = APIRouter()


@router.post("/chat")
def chat(req: ChatRequest):
    return process_chat(req.chat_id, req.message, course=req.course)


@router.get("/debug/{chat_id}")
def debug(chat_id: str):
    return get_chat_history(chat_id)


@router.get("/questionnaire", response_model=QuestionnaireResponse)
def questionnaire():
    questions = [Question(**q) for q in get_questionnaire()]
    return QuestionnaireResponse(questions=questions)


@router.post("/questionnaire/submit")
def submit_answers(payload: AnswerRequest):
    # verify answers
    # verification = verify_answers(payload.answers)

    # fetch available courses
    # course_list = get_questionnaire.__module__ and []
    # use service helper to get courses
    # try:
    #     from app.modules.ChatBot.service import get_available_courses, recommend_from_answers
    #     course_list = get_available_courses()
    # except Exception:
    #     course_list = []

    # if not verification.get("valid"):
    #     return verification

    with open("app\\roadmaps\\folders.json", "r", encoding="utf-8") as f:
        course_list = json.load(f)


    # call recommendation builder
    recommendation = recommend_from_answers(payload.answers, course_list)

    return {
        # "verification": verification,
        "recommendation": recommendation,
    }

