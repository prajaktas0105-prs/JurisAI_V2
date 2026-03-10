import re
from src.query import get_base_tools 

# Initialize core components: Vector Database, Large Language Model, and Prompt Factory
vector_db, llm, prompt_template = get_base_tools()

# Session store for managing multi-turn conversation history
store = {}

def get_juris_response(user_input: str, session_id: str = "user_session_1"):
    """
    Core RAG Agent logic: Orchestrates retrieval, context filtering, and response generation.
    Implements a fallback mechanism to handle queries not explicitly found in the document index.
    """
    user_input_lower = user_input.lower()
    
    # Extract numerical section identifiers to enable Metadata Filtering
    section_match = re.search(r'(?:section|sec|sec\.)?\s*(\d+)', user_input_lower)
    
    # --- STAGE 1: HYBRID RETRIEVAL STRATEGY ---
    # We prioritize 'Surgical Retrieval' (Metadata) but fallback to 'Semantic Search'
    search_kwargs = {"k": 6}
    if section_match:
        section_num = section_match.group(1)
        # Attempting a targeted search using the 'section' metadata tag established during ingestion
        docs = vector_db.similarity_search(user_input, k=3, filter={"section": section_num})
        
        # If metadata filter yields no results, we broaden the search to general semantic similarity
        if not docs:
            docs = vector_db.similarity_search(user_input, k=6)
    else:
        # Standard vector similarity search for non-section-specific queries
        docs = vector_db.similarity_search(user_input, k=6)

    # Consolidate retrieved document chunks into a single context string
    context_text = "\n\n".join([d.page_content for d in docs])

    # --- STAGE 2: DYNAMIC PROMPT CONSTRUCTION ---
    # We guide the LLM to differentiate between 'Grounded Knowledge' (PDF) 
    # and 'Parametric Knowledge' (Internal Training Data).
    system_prompt = (
        "You are JurisAI, a legal expert. Use the provided context to answer. "
        "If the answer is in the context, cite the Section and Page. "
        "If it is NOT in the context, use your IPC 1860 knowledge but clearly state "
        "'Note: Based on general IPC knowledge'."
        "\n\nCONTEXT:\n" + context_text
    )

    # --- STAGE 3: INFERENCE ---
    # Executing the call to the LLM with the structured context and user query
    response = llm.invoke([
        ("system", system_prompt),
        ("human", user_input)
    ])

    return response.content