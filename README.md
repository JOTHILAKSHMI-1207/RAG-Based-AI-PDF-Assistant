AI PDF Knowledge Assistant

An AI-powered PDF assistant built using Retrieval-Augmented Generation (RAG). It allows users to upload multiple PDF documents, ask questions about their content, and receive context-based answers using Google's Gemini API.

Features

- Upload and process multiple PDF documents.
- Extract text from PDFs using PyPDF.
- Split documents into smaller chunks using LangChain.
- Generate local embeddings using Hugging Face.
- Store document embeddings using ChromaDB.
- Retrieve relevant information through semantic similarity search.
- Generate context-based answers using Google's Gemini API.
- Maintain interactive chat history.
- Download generated answers as text files.
- Clear chat history.

Tech Stack

- Python
- Streamlit
- LangChain
- Google Gemini API
- Hugging Face Sentence Transformers
- ChromaDB
- PyPDF

RAG Workflow

PDF Upload → Text Extraction → Text Chunking → Embeddings → ChromaDB → Similarity Search → Gemini Response

Project Goal

To make information retrieval from multiple PDF documents easier through an interactive AI-powered question-answering system.

How to Run Locally

1. Clone this repository.

2. Install the required packages:
   
   pip install -r requirements.txt

3. Create a ".env" file in the project folder and add your Gemini API key:
   
   GEMINI_API_KEY=your_api_key_here

4. Run the application:
   
   python -m streamlit run app.py