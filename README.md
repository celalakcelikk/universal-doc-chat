# 📄 Universal Document Chat Assistant

AI-powered Streamlit app to chat with your documents — supports PDF, DOCX, and TXT formats with source-aware answers and page-level references.

<p align="left">
  <img src="https://img.shields.io/badge/Python-3.11+-blue?logo=python" />
  <img src="https://img.shields.io/badge/Framework-Streamlit-ff4b4b?logo=streamlit" />
  <img src="https://img.shields.io/badge/AI-OpenAI_API-412991?logo=openai" />
  <img src="https://img.shields.io/badge/License-MIT-green" />
</p>



## 🚀 Features

- 📚 **Multi-format support** – Upload and process `.pdf`, `.docx`, `.txt` documents.
- 🔎 **Smart QA** – Ask questions and get answers extracted from your files.
- 📄 **Source Linking** – Each answer includes document name and page number.
- 🌐 **Multilingual Support** – Detects and translates user input if needed.
- 💡 **General Chat Mode** – Still responds if question isn’t document-related.


## 🎥 Demo
![](assets/demo.gif)

## 🧱 Project Structure

```
universal-doc-chat/
├── data/faiss_index/         # FAISS vector index storage
├── docs/                     # Your PDF, DOCX, TXT files
├── scripts/                  # Shell scripts (run, lint, etc.)
├── src/
│   ├── services/             # LLM interaction logic
│   └── utils/                # Chunking, formatting, logging, etc.
├── app.py                    # Streamlit interface
├── requirements.txt
├── .env.example              # Env variables template
├── README.md
```

## ⚙️ Installation

```bash
# 1. Clone the repository
git clone https://github.com/YOUR_USERNAME/universal-doc-chat.git
cd universal-doc-chat

# 2. Create and activate virtual environment
python -m venv .venv
source .venv/bin/activate   # On Windows: .venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Set up environment variables
cp .env.example .env
# Fill in your OpenAI API Key in the .env file
```

## 🧠 Usage

```bash
# Run the Streamlit app
streamlit run app.py
```

## 📝 Sample Files

The `docs/` folder includes:

- `java_tutorial.pdf`
- `python_tutorial.pdf`

You can add your own documents to this folder.

## 📌 Notes

- Uses FAISS for semantic search with OpenAI `text-embedding-3-large`.
- LLM answers are generated using `gpt-4o-mini` (or your selected model).
- Questions outside document context are routed to general chat.

## 📃 License

MIT License