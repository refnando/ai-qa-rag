# rag/pipeline.py

from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import Chroma
from langchain_core.documents import Document

import os

def build_rag():
    embeddings = OpenAIEmbeddings()

    # Manual documents created
    docs = [
        Document(page_content="The company offers personal loans up to $50,000."),
        Document(page_content="Loans are only available in the United States."),
        Document(page_content="Interest rates range from 5% to 15%."),
    ]

    db = Chroma.from_documents(docs, embeddings, persist_directory="./chroma")
    return db


def query_rag(question: str):
    db = build_rag()

    results = db.similarity_search(question, k=2)
    context = " ".join([doc.page_content for doc in results])

    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

    response = llm.invoke(f"""
    Answer ONLY using this context:
    {context}

    Question: {question}
    """)

    return response.content