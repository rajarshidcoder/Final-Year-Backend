import os
from uuid import uuid4

from dotenv import load_dotenv

try:
    from google import genai
except ImportError:  # pragma: no cover - handled gracefully at runtime
    genai = None

from app.modules.ChatBot.memory import chats
import json
from pathlib import Path

load_dotenv()

api_key = os.getenv("GEMINI_KEY")
model_name = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

client = genai.Client(api_key=api_key) if api_key and genai is not None else None


# Static questionnaire used by the routes
QUESTIONS = [
    {
        "id": 1,
        "text": "What kind of work sounds most exciting to you?",
        "options": [
            "Making apps/websites people use",
            "Solving complex logical problems",
            "Working with robots, electronics, or hardware",
            "Working with data and finding patterns",
            "Creating games",
        ],
    },
    {
        "id": 2,
        "text": "Which school subjects did you enjoy the most?",
        "options": [
            "Art/design",
            "Math/Logic",
            "Physics/Electronics",
            "Statistics",
        ],
    },
    {
        "id": 3,
        "text": "When you start a new hobby, what do you enjoy most?",
        "options": [
            "Making things look good",
            "Understanding how things work",
            "Building physical things",
            "Experimenting and discovering patterns",
        ],
    },
    {
        "id": 4,
        "text": "If money wasn't a factor, what would you love to spend your time building?",
        "options": [
            "Beautiful apps/websites",
            "Powerful software/tools",
            "Smart assistants/robots",
            "Games",
            "Security tools",
        ],
    },
]


def get_questionnaire():
    return QUESTIONS

def recommend_from_answers(answer_items: list, course_list: list):
    """Build the mentor prompt from answers and call the LLM to get a recommendation."""
    # Build mapping
    answers_map = {int(item.get("question_id") if isinstance(item, dict) else getattr(item, "question_id")): (
        item.get("selected") if isinstance(item, dict) else getattr(item, "selected")
    ) for item in answer_items}

    q1 = answers_map.get(1, "")
    q2 = answers_map.get(2, "")
    q3 = answers_map.get(3, "")
    q4 = answers_map.get(4, "")

    course_list_text = "\n".join(f"- {c}" for c in course_list) if course_list else "(no courses available)"

    user_prompt = f"""
You are an experienced Computer Science career mentor.

Your task is to recommend the most suitable learning path based on the student's answers to a career assessment questionnaire.

## Student's Answers

Q1. What kind of work sounds most exciting to you?
Answer: {q1}

Q2. Which school subjects did you enjoy the most, and why?
Answer: {q2}

Q3. When you start a new hobby, what do you enjoy most?
Answer: {q3}

Q4. If money wasn't a factor, what would you love to spend your time building?
Answer: {q4}

## Available Courses

{course_list_text}

## Instructions

1. Analyze the student's interests, strengths, and motivations from their answers.
2. Compare the student's profile against every available course.
3. Recommend ONE best course as the final recommendation.
4. If the student's answers are mixed, recommend a beginner-friendly course that exposes them to multiple areas before specialization.
5. Do not recommend courses that require advanced knowledge
6. Only select from given course list and only from there.
7. Suggest basics always before going into advanced topic

Give answer as -

Course Name:
Course Name as from List:
Why this is the best choice:
Future Career Opportunities:
"""

    # Use the existing call_llm wrapper which expects a messages list
    messages = [
        {"role": "system", "content": "You are an experienced Computer Science career mentor."},
        {"role": "user", "content": user_prompt},
    ]

    print(messages)
    rec = call_llm(messages)
    return rec


def _build_system_prompt(course: str | None = None) -> str:
    base_prompt = "You are a helpful assistant."
    if not course:
        return base_prompt

    return (
        f"{base_prompt} High priority context: The user is interested in the course '{course}'. "
        "Always tailor your answers specifically to this course topic and use it as the primary context for suggestions and help the user to guide in this topic."
    )


def _ensure_course_context(messages, course: str | None = None):
    if not course:
        return messages

    course_context = _build_system_prompt(course)

    for msg in messages:
        if msg.get("role") == "system" and "High priority context" in msg.get("content", ""):
            msg["content"] = course_context
            return messages

    for msg in messages:
        if msg.get("role") == "system":
            msg["content"] = f"{msg['content']} {course_context}"
            return messages

    messages.insert(0, {"role": "system", "content": course_context})
    return messages


def _build_prompt(messages):
    system_prompt = "\n".join(
        msg["content"] for msg in messages if msg.get("role") == "system"
    ) or _build_system_prompt()

    conversation_parts = []
    for msg in messages:
        if msg.get("role") == "system":
            continue
        role = "User" if msg.get("role") == "user" else "Assistant"
        conversation_parts.append(f"{role}: {msg.get('content', '')}")

    prompt = "\n".join(conversation_parts).strip()
    if not prompt:
        prompt = "Hello"

    return system_prompt, prompt


def call_llm(messages):
    if client is None:
        return "Gemini client is not configured. Please set the GEMINI_KEY environment variable."

    try:
        system_prompt, prompt = _build_prompt(messages)
        response = client.models.generate_content(
            model=model_name,
            contents=prompt,
            config={"system_instruction": system_prompt},
        )
        return getattr(response, "text", str(response))
    except Exception as exc:
        return f"Error generating response: {exc}"


def process_chat(chat_id: str | None, message: str, course: str | None = None):
    if chat_id is None:
        chat_id = str(uuid4())
        chats[chat_id] = [{"role": "system", "content": _build_system_prompt(course)}]
    else:
        if chat_id in chats:
            _ensure_course_context(chats[chat_id], course)

    if chat_id not in chats:
        return {"error": "Invalid chat_id"}

    chats[chat_id].append({"role": "user", "content": message})
    reply = call_llm(chats[chat_id])
    chats[chat_id].append({"role": "assistant", "content": reply})

    return {"chat_id": chat_id, "reply": reply}


def get_chat_history(chat_id: str):
    if chat_id not in chats:
        return {"error": "Invalid chat_id"}

    return {"chat_id": chat_id, "history": chats[chat_id]}