from pypdf import PdfReader



from pypdf import PdfReader

def load_pdf(pdf_file):
    if hasattr(pdf_file, "seek"):
        pdf_file.seek(0)

    reader = PdfReader(pdf_file)
    documents = []

    source_name = getattr(pdf_file, "name", "Uploaded PDF")

    for page_number, page in enumerate(reader.pages):
        text = page.extract_text()

        if text:
            documents.append({
                "text": text,
                "page": page_number + 1,
                "source": source_name
            })

    return documents




def split_into_chunks(documents, chunk_size=500, overlap=100):
    chunks = []

    for document in documents:
        text = document["text"]
        page = document["page"]
        source = document.get("source", "Unknown PDF")

        start = 0

        while start < len(text):
            end = start + chunk_size
            chunk_text = text[start:end]

            chunks.append({
                "text": chunk_text,
                "page": page,
                "source": source
            })

            start += chunk_size - overlap

    return chunks



from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

# Load embedding model
embedding_model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)


def create_vector_database(chunks):

    texts = [chunk["text"] for chunk in chunks]

    embeddings = embedding_model.encode(
        texts,
        convert_to_numpy=True
    )

    embeddings = embeddings.astype("float32")

    faiss.normalize_L2(embeddings)

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatIP(dimension)

    index.add(embeddings)

    return index



def retrieve_chunks(question, chunks, index, top_k=3):

    query_embedding = embedding_model.encode(
        [question],
        convert_to_numpy=True
    )

    query_embedding = query_embedding.astype("float32")

    faiss.normalize_L2(query_embedding)

    scores, indices = index.search(
        query_embedding,
        min(top_k, len(chunks))
    )

    results = []

    for idx in indices[0]:

        if idx != -1:
            results.append(chunks[idx])

    return results




import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    try:
        import streamlit as st
        api_key = st.secrets["GROQ_API_KEY"]
    except Exception:
        api_key = None

if not api_key:
    raise ValueError("GROQ_API_KEY not found. Please configure it.")

from groq import Groq

client = Groq(api_key=api_key)




def generate_answer(question, retrieved_chunks):

    context = ""

    for chunk in retrieved_chunks:

        context += (
            f"\n[Page {chunk['page']}]\n"
            f"{chunk['text']}\n"
        )

    prompt = f"""
    Answer the question using only the context below.

    If the answer is not available in the context,
    say that the information is not available
    in the uploaded document.

    Context:
    {context}

    Question:
    {question}

    Provide a clear answer with page citations.
    """

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2
    )

    return response.choices[0].message.content
