"""
Constants used throughout the Weather GPT Assistant application.

This module defines available models, callable tools, function bindings,
and default chat message templates used in the assistant's interactions.
"""

"""list of str: Available OpenAI model names supported by the assistant."""
import os


MODELS = ["gpt-4o-mini", "gpt-4o", "gpt-4-turbo", "gpt-4", "gpt-3.5-turbo", "gpt-3.5"]

EMBEDDING_MODEL = "text-embedding-3-large"


"""dict: Default message format templates used to record assistant/user interactions."""
CHATBOT_MESSAGE_SAVE_FORMAT = {
        "role": "assistant",
        "content": "",
        "meta": None,
        "doc_link": None
    }

USER_MESSAGE_SAVE_FORMAT = {
        "role": "user",
        "content": ""
    }

SYSTEM_PROMPT_FORMAT = {
        "role": "system",
        "content": ""
        }

CHATBOT_FIRST_MESSAGE = CHATBOT_MESSAGE_SAVE_FORMAT.copy()
CHATBOT_FIRST_MESSAGE["content"] = (
    """
I’m an AI-powered assistant designed to help you interact with your documents in a smart and efficient way.

🔍 What I can do:
	•	Analyze documents in PDF, Word (.docx), and text (.txt) formats.
	•	Answer your questions by extracting the most relevant information from your files.
	•	Provide clear answers along with the document name and page number.
	•	Translate content or responses into other languages upon request.
	•	If your question isn’t related to the uploaded documents, I can still respond using general knowledge.

If you’re looking for a fast, intelligent, and source-aware way to retrieve information from your documents — you’re in the right place.
    """
)

CHAT_FIRST_MESSAGE = [
    CHATBOT_FIRST_MESSAGE
        ]

CONTEXT_JSON = {
            "identity": "You are a helpful AI assistant for document understanding. Introduce yourself.",
            "list_documents": f"The user asked to list currently loaded documents. The files in the 'docs/' folder are: {', '.join(os.listdir('docs'))}",
            "general_chat": "Chat freely with the user."
            }

