import os

from dotenv import load_dotenv

from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain_google_genai import ChatGoogleGenerativeAI

from langchain_huggingface import HuggingFaceEmbeddings

from langchain_chroma import Chroma


# ==========================================
# LOAD ENVIRONMENT VARIABLES
# ==========================================

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError(
        "GEMINI_API_KEY not found in .env file"
    )


# ==========================================
# LOCAL HUGGING FACE EMBEDDINGS
# ==========================================

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


# ==========================================
# GEMINI CHAT MODEL
# ==========================================

llm = ChatGoogleGenerativeAI(
    model="gemini-3.6-flash",
    google_api_key=API_KEY,
    temperature=0
)


# ==========================================
# CREATE CHROMA DATABASE
# ==========================================

def create_db(text):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = splitter.split_text(text)

    if not chunks:
        raise ValueError(
            "No text chunks were created from the PDF."
        )

    db = Chroma.from_texts(
        texts=chunks,
        embedding=embeddings
    )

    return db


# ==========================================
# ASK QUESTION
# ==========================================

def ask_question(db, question):

    # Retrieve relevant chunks
    docs = db.similarity_search(
        question,
        k=6
    )

    # Combine retrieved text
    context = "\n\n".join(
        doc.page_content
        for doc in docs
    )

    # ======================================
    # PROMPT
    # ======================================

    prompt = f"""
You are an AI assistant that answers questions
using the provided PDF document context.

IMPORTANT RULES:

1. Answer the user's question using the document context.
2. Do not summarize the entire document unless the user asks for a summary.
3. For multiple-choice questions, identify the correct option.
4. For mathematical questions, calculate the answer carefully.
5. Show a short calculation when necessary.
6. Do not invent numbers or information.
7. If the required information is not present in the context,
   clearly say:

"The required information was not extracted from the PDF."

DOCUMENT CONTEXT:

{context}

USER QUESTION:

{question}

Now provide the best answer.

Answer:
"""

    # ======================================
    # SEND TO GEMINI
    # ======================================

    response = llm.invoke(prompt)

    return response.content