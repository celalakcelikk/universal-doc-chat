
from langchain_openai import ChatOpenAI
import openai
from src.utils.prompts import CLASSIFY_SYSTEM_PROMPT, METHOD_CLASSIFY_FUNC_PROMPT
import os
from langchain.chains.qa_with_sources import load_qa_with_sources_chain

from src.utils.constants import USER_MESSAGE_SAVE_FORMAT, SYSTEM_PROMPT_FORMAT, CONTEXT_JSON

def get_intent(user_msg: str, model="gpt-4o-mini") -> str:
    user_prompt = CLASSIFY_SYSTEM_PROMPT.copy()
    user_prompt["content"] = user_msg
    messages = [
        CLASSIFY_SYSTEM_PROMPT,
        user_prompt
        ]
    response = openai.chat.completions.create(
        model=model,
        messages=messages,
        tools=[METHOD_CLASSIFY_FUNC_PROMPT],
        tool_choice="auto"
    )
    intent = response.choices[0].message.tool_calls[0].function.arguments
    print(intent)
    return eval(intent)["intent"]

def smart_qa_router(query: str, vector_store, top_k: int = 3, model="gpt-4o-mini"):
    intent = get_intent(user_msg=query)
    if intent == "document_qa":
        # DOC-BASED RETRIEVAL
        retriever = vector_store.as_retriever(search_kwargs={"k": top_k})
        docs = retriever.get_relevant_documents(query)

        llm = ChatOpenAI(model=model, temperature=0.3)
        chain = load_qa_with_sources_chain(llm, chain_type="stuff")
        result = chain({"question": query, "input_documents": docs}, return_only_outputs=True)

        output_text = result["output_text"]
        if "SOURCES:" in output_text:
            answer, sources = output_text.split("SOURCES:")
            answer = answer.strip()
            sources = sources.strip().split(", ")
        else:
            answer = output_text.strip()
            sources = []

        print("🧠 GPT Answer:\n", answer)
        print("\n🔍 Sources:")
        for doc in docs:
            print(sources)
            print(doc)
            meta = doc.metadata
            print("meta", meta)
            page = meta.get("page")
            abs_path = os.path.abspath(os.path.join("docs", meta["source"]))
            source_link = None
            print(meta["source"] in sources, page is not None)
            if meta["source"] in sources and page is not None:
                anchor = (
                    f"<a href=\"file://{abs_path}#page={page}\" target=\"_blank\" rel=\"noopener noreferrer\">"
                    f"📄 {meta['source']} - page {page}</a>"
                )
                # Print the anchor (useful for Jupyter stdout); in Streamlit render with st.markdown(anchor, unsafe_allow_html=True)
                print(anchor)
                source_link = anchor
            else:
                # Fallback: if file exists create a link to the file; otherwise show a plain chunk reference
                if os.path.exists(abs_path):
                    anchor = (
                        f"<a href=\"file://{abs_path}\" target=\"_blank\" rel=\"noopener noreferrer\">"
                        f"📄 {meta['source']}</a>"
                    )
                else:
                    anchor = f"📄 {meta['source']} | 🧩 Chunk #{meta.get('position')}"
            
            return answer, source_link, "document_qa"

    else:
        system_prompt = SYSTEM_PROMPT_FORMAT.copy()
        system_prompt["content"] = CONTEXT_JSON.get(intent, "Answer the user's request.")
        
        user_prompt = USER_MESSAGE_SAVE_FORMAT.copy()
        user_prompt["content"] = query
        llm = ChatOpenAI(model=model, temperature=0.3)
        response = llm.invoke([system_prompt,
                               user_prompt
                               ])
        answer = response.content
        
        return answer, None, intent

