# Universal Doc Chat

A Streamlit chat app that answers questions from a document set and links the answer back to the source file and page.

![Python](https://img.shields.io/badge/Python-3.11+-3776ab?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-ff4b4b?logo=streamlit&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-1c3c3c)
![FAISS](https://img.shields.io/badge/FAISS-vector%20search-555)
![License: MIT](https://img.shields.io/badge/License-MIT-green)

![Demo](assets/demo.gif)

## How it works

1. **Intent routing.** Every message first goes through an OpenAI function call that classifies it as `document_qa`, `list_documents`, `identity` or `general_chat`.
2. **Retrieval.** `document_qa` questions search a FAISS index built with `text-embedding-3-large`.
3. **Answer with sources.** A LangChain QA-with-sources chain writes the answer. When the chain names a source that matches the retrieved chunk, the app shows a link to that file and page.
4. **Everything else.** The other intents are answered directly by the chat model, with a short system prompt for each.

You can pick the chat model (`gpt-4o-mini`, `gpt-4o` and others) in the sidebar.

## Run it

```bash
git clone https://github.com/celalakcelikk/universal-doc-chat.git
cd universal-doc-chat
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # add OPENAI_API_KEY
streamlit run app.py
```

## Documents

The repo ships with a FAISS index in `data/faiss_index/`, built from the two sample PDFs in `docs/` (a Java and a Python tutorial). The app loads that index at startup. Building an index from your own files is not part of this repo yet.

## Project layout

```
app.py                  Streamlit UI and chat loop
src/services/gpt_tools.py   intent router and QA-with-sources chain
src/utils/              chunking, prompts, constants, logging, vector store loader
data/faiss_index/       prebuilt FAISS index
docs/                   sample PDFs the index was built from
```

## License

MIT
