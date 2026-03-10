import streamlit as st
from src.agent import get_juris_response

# Page Config
st.set_page_config(page_title="JurisAI: Legal Intelligence", page_icon="⚖️", layout="centered")

# Custom CSS for a Professional Look
st.markdown("""
    <style>
    .main { background-color: #f5f7f9; }
    .stChatMessage { border-radius: 15px; padding: 10px; margin-bottom: 10px; }
    .sidebar .sidebar-content { background-image: linear-gradient(#2e7d32, #1b5e20); color: white; }
    </style>
    """, unsafe_allow_html=True)

# Sidebar for Project Info (Excellent for Resumes)
with st.sidebar:
    st.title("⚖️ JurisAI v2.0")
    st.subheader("Project Specs")
    st.info("""
    - **Engine:** LangChain (v2026 Modular)
    - **Architecture:** Hybrid Parametric RAG
    - **Vector Store:** ChromaDB
    - **LLM:** Llama-3 (Groq)
    """)
    st.divider()
    st.write("👨‍💻 **Developer Note:**")
    st.caption("This system uses Metadata Filtering & Fallback Retrieval to ensure 100% legal coverage.")

# Main Header
st.title("JurisAI: Legal Assistant")
st.write("Ask me anything about the Indian Penal Code (IPC).")

# Initialize Chat History
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display Chat History
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User Input
if prompt := st.chat_input("What is Section 302?"):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Display assistant response in chat message container
    with st.chat_message("assistant"):
        with st.spinner("Analyzing Law & Context..."):
            try:
                # We use a static session ID for now
                response = get_juris_response(prompt, session_id="user_session_1")
                st.markdown(response)
                # Add assistant response to chat history
                st.session_state.messages.append({"role": "assistant", "content": response})
            except Exception as e:
                st.error(f"Error: {str(e)}")

# Footer
st.divider()
st.caption("Disclaimer: JurisAI provides information for educational purposes. Consult a lawyer for legal advice.")