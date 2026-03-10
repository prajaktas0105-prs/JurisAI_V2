⚖️ JurisAI v2: Advanced Legal RAG Assistant
JurisAI is a specialized Retrieval-Augmented Generation (RAG) system designed to provide accurate legal definitions and punishments from the Indian Penal Code (IPC) 1860. It features a "Confidence-Gated" architecture to prevent hallucinations and ensure legal citations are precise.

🚀 Key Features
Surgical Metadata Retrieval: Uses custom regex tagging to link specific IPC sections to document chunks.

Confidence-Gated Fallback: A two-tier logic that identifies when the database lacks information and switches to general knowledge with a clear disclaimer.

Context-Aware Chunking: Optimized 700-character windows with 300-character overlap to keep legal definitions intact.

Privacy-First Vector DB: Powered by ChromaDB for local, secure data processing.

📂 Project Structure
Plaintext
JurisAI_V2/
├── data/               # Source PDF (IPC 1860)
├── chroma_db/          # Local Vector Database (Auto-generated)
├── src/                # Core Logic
│   ├── helper.py       # Embeddings & LLM configuration
│   ├── query.py        # Base components factory
│   ├── prompt.py       # System instructions & CITATION rules
│   ├── ingest.py       # PDF Processing & Metadata Tagging
│   └── agent.py        # The Brain: Search logic & Fallback Tier
├── app.py              # Streamlit User Interface
├── .env                # API Keys (GROQ_API_KEY)
└── requirements.txt    # Python Dependencies
🛠️ Installation & Setup
1. Environment Setup
I recommend using a fresh virtual environment to avoid dependency conflicts.

Bash
# Create venv
python -m venv venv

# Activate venv
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate
2. Install Dependencies
Bash
pip install -r requirements.txt
3. Configuration
Create a .env file in the root directory:

Plaintext
GROQ_API_KEY=your_api_key_here
⚡ How to Run
Step 1: Ingest Data
Process the PDF and build the local vector database.

Bash
python -m src.ingest
Step 2: Launch App
Start the Streamlit interface.

Bash
streamlit run app.py
🧠 Technical Implementation Details
The "Lost in the Middle" Solution
To prevent the LLM from ignoring information in long contexts, we limited retrieval to the Top 3-5 most relevant chunks. By using Metadata Filtering for specific section queries, we ensure the correct law is always at the top of the context window.

Confidence Scoring
The system uses L2 Distance metrics from ChromaDB.

Distance < 2.0: High confidence; the answer is pulled directly from the PDF.

Distance > 2.2: Low confidence; the system triggers a Parametric Fallback, providing a general knowledge answer with a "Note" warning to the user.

📜 Disclaimer
This tool is for educational and research purposes only. It does not constitute official legal advice.