from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
import os

load_dotenv()

def load_pdf_and_create_chain(pdf_path):

    loader = PyPDFLoader(pdf_path)
    documents = loader.load()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500, chunk_overlap=50
    )
    chunks = splitter.split_documents(documents)

    embeddings = HuggingFaceEmbeddings(
        model_name='all-MiniLM-L6-v2'
    )
    vectorstore = FAISS.from_documents(chunks, embeddings)
    retriever = vectorstore.as_retriever(search_kwargs={'k': 3})

    llm = ChatGroq(
        model_name='llama-3.3-70b-versatile',
        api_key=os.getenv('GROQ_API_KEY')
    )

    def answer_question(question):
        docs = retriever.invoke(question)
        context = "\n\n".join([d.page_content for d in docs])
        prompt = f"""Use the context below to answer the question.
        
Context:
{context}

Question: {question}

Answer:"""
        response = llm.invoke(prompt)
        return response.content

    return answer_question