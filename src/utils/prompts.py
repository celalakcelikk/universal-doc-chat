"""
Prompt templates and tool call schemas for the Weather GPT Assistant.

This module defines system prompts for different interaction styles and
function-calling definitions for today's weather and forecast tools.
"""

from datetime import datetime
from src.utils.constants import USER_MESSAGE_SAVE_FORMAT, SYSTEM_PROMPT_FORMAT

METHOD_CLASSIFY_FUNC_PROMPT = {
    "type": "function",
    "function": {
        "name": "route_user_message",
        "description": "Classify the user message based on its intent",
        "parameters": {
            "type": "object",
            "properties": {
                "intent": {
                    "type": "string",
                    "enum": [
                        "identity",
                        "list_documents",
                        "document_qa",
                        "general_chat",
                    ],
                }
            },
            "required": ["intent"],
        },
    },
}

CLASSIFY_SYSTEM_PROMPT = SYSTEM_PROMPT_FORMAT.copy()
CLASSIFY_SYSTEM_PROMPT["content"] = """
You are an intent classification assistant. Your task is to classify user questions into one of the following four categories:

- "document_qa": The question is asking something that can potentially be answered based on the uploaded documents (such as PDF, Word, or text files). Examples: 
  - "What is Java?"
  - "Explain Python classes."
  - "What is mentioned about safety rules?"
  - "What does tutorial 3 cover in the Java document?"

- "list_documents": The user is asking which documents are currently uploaded. Examples:
  - "What documents have been uploaded?"
  - "Which PDFs are available?"
  - "List the files you can access."

- "identity": The user is asking who you are or what your capabilities are. Examples:
  - "Who are you?"
  - "What can you do?"
  - "Tell me about your functions."

- "general_chat": All other general or unrelated questions, greetings, small talk, etc. Examples:
  - "How are you?"
  - "Tell me a joke."
  - "Translate this sentence to French."

Be careful: Even if the user doesn't mention the word 'document', if the question is factual or technical and might be answered from existing documents, mark it as `"document_qa"`.

Only return a JSON like: {"intent": "document_qa"}
"""

CLASSIFY_USER_PROMPT = USER_MESSAGE_SAVE_FORMAT.copy()

USER_PROMPT = USER_MESSAGE_SAVE_FORMAT.copy()
USER_PROMPT["content"] = (
    "Answer the user's question based on the following document content.\n\n"
    "{context}\n\n"
    "Question: {query}\nAnswer:"
)
