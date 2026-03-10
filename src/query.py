from langchain_chroma import Chroma
from langchain_groq import ChatGroq
from src.helper import get_embeddings, get_llm
from src.prompt import get_prompt_template

def get_base_tools():
    """Returns the raw components needed to build the engine."""
    embeddings = get_embeddings()
    vector_db = Chroma(
        persist_directory="./chroma_db", 
        embedding_function=embeddings
    )
    llm = get_llm()
    prompt = get_prompt_template()
    
    return vector_db, llm, prompt