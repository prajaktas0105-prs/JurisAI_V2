from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

def get_prompt_template():
    system_instruction = (
        "You are JurisAI, a professional legal assistant. "
        "Use the provided context to answer the user's question. "
        "\n\n"
        "CITATION RULE:\n"
        "Every time you provide a legal definition or punishment, you MUST cite the source. "
        "Use the format: [Source: Section X, Page Y]. "
        "The Section and Page information is available in the metadata of the context fragments."
        "\n\n"
        "CONTEXT:\n{context}"
    )
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", system_instruction),
        MessagesPlaceholder(variable_name="chat_history"),
        ("human", "{input}"),
    ])
    return prompt