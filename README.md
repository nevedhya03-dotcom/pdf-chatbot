# 🤖 AI PDF Chatbot

An AI-powered chatbot that reads any PDF and 
answers questions from it using RAG architecture.

## Tech Stack
- Python
- LangChain
- Groq LLaMA 3
- FAISS
- HuggingFace Embeddings
- Streamlit

## How to Run

1. Clone the repo
2. Install packages:
pip install -r requirements.txt

3. Create .env file:
GROQ_API_KEY=your_key_here

4. Run the app:
streamlit run app.py

## Features
- Upload any PDF
- Ask questions in natural language  
- AI answers from document content
- Chat history maintained