import os
from dotenv import load_dotenv
load_dotenv()
from src.utils.database import load_vector_store
from IPython.display import Markdown

from src.services.gpt_tools import smart_qa_router
from src.utils.formatter import escape_html
import streamlit as st
from src.utils.constants import (CHAT_FIRST_MESSAGE, USER_MESSAGE_SAVE_FORMAT, 
                                 CHATBOT_MESSAGE_SAVE_FORMAT, MODELS)

from src.utils.logging import configure_logging, get_logger
configure_logging()
logger = get_logger(__name__)
vector_store = load_vector_store()

st.set_page_config(page_title="📄 Smart Document Q&A Assistant", layout="centered")

st.title("📄 Smart Document Q&A Assistant")

with st.sidebar:
    st.header("⚙️ Settings")

    st.subheader("Model")
    model_name = st.selectbox(
        "OpenAI Model",
        MODELS,
        index=0
    )
    st.subheader("Actions")
    if st.button("🧹 Clear Conversation"):
        st.session_state.clear()
        st.rerun()

# Initialize chat message history on first run or after reset
if "messages" not in st.session_state:
    st.session_state.messages = CHAT_FIRST_MESSAGE.copy()

# Render chat messages from session state
chat_box = st.container()
with chat_box:
    for m in st.session_state.messages:
        if m["role"] == "user":
            safe = escape_html(m["content"])
            with st.chat_message("user"):
                st.markdown(m["content"])
        else:
            with st.chat_message("assistant"):
                st.markdown(m["content"])
                meta = m.get("meta")
                if meta:
                    if m.get("doc_link") is not None:
                        st.markdown(m.get("doc_link"), unsafe_allow_html=True)
                    st.markdown(
                        f"<div style='opacity: 0.6; font-size: 0.85rem; font-style: italic;color:green'>{meta}</div>",
                        unsafe_allow_html=True,
                    )

# Input box for user messages
user_msg = st.chat_input("Type a message (press Enter to send)…")


if user_msg and user_msg.strip():
    logger.info(f"The Model Name is '{model_name}'")
    user_message_prompt = USER_MESSAGE_SAVE_FORMAT.copy()
    user_message_prompt["content"] = user_msg
    st.session_state.messages.append(user_message_prompt)
    
    with st.chat_message("user"):
        st.markdown(user_msg)
    
    with st.spinner("Thinking..."):
        chatbot_answer,doc_link, intent = smart_qa_router(query=user_msg, top_k=1, model=model_name, vector_store=vector_store)
        with st.chat_message("assistant"):
            params_info = f"Model: `{model_name}` - Intent: `{intent}`"
            chatbot_message_prompt = CHATBOT_MESSAGE_SAVE_FORMAT.copy()
            chatbot_message_prompt["content"] = chatbot_answer 
            chatbot_message_prompt["meta"] = params_info
            chatbot_message_prompt["doc_link"] = doc_link
            st.session_state.messages.append(chatbot_message_prompt)
            logger.info(f"Prompt of Chatbot Message is '{chatbot_message_prompt}'")
            st.markdown(chatbot_answer)
            st.markdown(doc_link, unsafe_allow_html=True)
            st.markdown(
            f"<div style='opacity: 0.6; font-size: 0.85rem; font-style: italic;color:green'>{params_info}</div>",
            unsafe_allow_html=True)
    st.rerun()