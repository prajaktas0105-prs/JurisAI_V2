import os
import re
from langchain_community.document_loaders import PyMuPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter 
from langchain_chroma import Chroma
from src.helper import get_embeddings

def extract_section_number(text):
    """
    Heuristic-based regex to identify legal section markers.
    Captures various formats like 'Section 302', 'Sec. 302', or '302.' 
    at the start of lines to ensure high-precision metadata tagging.
    """
    # Regex 1: Identifies explicit labels (Section/Sec)
    match = re.search(r'(?:Section|Sec|Sec\.)\s*(\d+)', text, re.IGNORECASE)
    if not match:
        # Regex 2: Fallback for numerical list headers typical in IPC formatting
        match = re.search(r'^\s*(\d+)\.', text, re.MULTILINE)
    return match.group(1) if match else None

def process_pdf():
    """
    Orchestrates the data ingestion pipeline: Loading, Chunking, Tagging, and Vectorization.
    """
    print("Step 1: Loading PDF document...")
    loader = PyMuPDFLoader("data/contract.pdf")
    data = loader.load()

    print("Step 2: Splitting text into context-aware chunks...")
    # Configuration: 700/300 split optimized for legal text density.
    # Higher overlap prevents 'context fracture' where a law is split across two chunks.
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=700,
        chunk_overlap=300,
        separators=["\nSection ", "\n\n", "\n", " "]
    )
    raw_chunks = text_splitter.split_documents(data)
    
    print("Step 3: Applying Metadata-First Tagging...")
    final_chunks = []
    for chunk in raw_chunks:
        section = extract_section_number(chunk.page_content)
        if section:
            # Metadata tagging enables 'Surgical Retrieval' in the Agent layer
            chunk.metadata["section"] = str(section)
        final_chunks.append(chunk)

    print(f"Step 4: Vectorizing and storing {len(final_chunks)} chunks in ChromaDB...")
    # Persisting the index locally for data privacy and zero-latency retrieval
    Chroma.from_documents(
        documents=final_chunks,
        embedding=get_embeddings(),
        persist_directory="./chroma_db"
    )
    print("✅ Ingestion Pipeline Complete.")

if __name__ == "__main__":
    process_pdf()