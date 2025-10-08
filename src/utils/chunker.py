from typing import List, Dict
from langchain.text_splitter import RecursiveCharacterTextSplitter

def chunk_with_metadata(raw_chunks: List[Dict], chunk_size=500, overlap=50) -> List[Dict]:
    splitter = RecursiveCharacterTextSplitter(chunk_size=chunk_size, chunk_overlap=overlap)
    final_chunks = []
    
    for chunk in raw_chunks:
        split_docs = splitter.create_documents([chunk["text"]])
        for i, doc in enumerate(split_docs):
            final_chunks.append({
                "text": doc.page_content,
                "source": chunk["source"],
                "page": chunk["page"],
                "position": i
            })
    
    return final_chunks

