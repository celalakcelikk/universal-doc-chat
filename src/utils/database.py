import streamlit as st
import faiss
import pickle
import os
from langchain.vectorstores import FAISS
from langchain.embeddings import OpenAIEmbeddings
from src.utils.constants import EMBEDDING_MODEL

@st.cache_resource
def load_vector_store():
    embeddings = OpenAIEmbeddings(model=EMBEDDING_MODEL)
    abs_path = os.path.abspath(os.path.join("data", "faiss_index"))
    return FAISS.load_local(abs_path, embeddings, allow_dangerous_deserialization=True)

vector_store = load_vector_store()