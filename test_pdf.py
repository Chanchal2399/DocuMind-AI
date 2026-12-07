

# from rag_pipeline import (
#     load_pdf,
#     split_into_chunks,
#     create_vector_database
# )

# # Read PDF
#documents = load_pdf("sample.pdf")

# print("PDF Pages:", len(documents))

# # Split into chunks
# chunks = split_into_chunks(documents)

# print("Total Chunks:", len(chunks))

# Create vector database
# index = create_vector_database(chunks)

# print("Vector Database Created Successfully!")

# print("Total Vectors:", index.ntotal)



# def retrieve_chunks(question, chunks, index, top_k=3):

#     query_embedding = embedding_model.encode(
#         [question],
#         convert_to_numpy=True
#     )

#     query_embedding = query_embedding.astype("float32")

#     faiss.normalize_L2(query_embedding)

#     scores, indices = index.search(
#         query_embedding,
#         min(top_k, len(chunks))
#     )

#     results = []

    # for idx in indices[0]:

    #     if idx != -1:
    #         results.append(chunks[idx])

    # return results


# from rag_pipeline import (
#     load_pdf,
#     split_into_chunks,
#     create_vector_database,
#     retrieve_chunks
# )

# documents = load_pdf("sample.pdf")
# print("1. PDF Reading: SUCCESS")

# chunks = split_into_chunks(documents)
# print("2. Chunking: SUCCESS")

# index = create_vector_database(chunks)
# print("3. FAISS Database: SUCCESS")

# question = "What are the features of Python?"

# results = retrieve_chunks(question, chunks, index)

# print("4. Semantic Search: SUCCESS")
# print("\nRetrieved Information:")

# or result in results:
#     print("Page:", result["page"])
#     print(result["text"])


from rag_pipeline import (
    load_pdf,
    split_into_chunks,
    create_vector_database,
    retrieve_chunks,
    generate_answer
)

# Step 1: Read PDF
documents = load_pdf("sample.pdf")
print("1. PDF Reading: SUCCESS")

# Step 2: Create chunks
chunks = split_into_chunks(documents)
print("2. Chunking: SUCCESS")

# Step 3: Create FAISS database
index = create_vector_database(chunks)
print("3. FAISS Database: SUCCESS")

# Step 4: Retrieve relevant information
question = "What is Python and what are its features?"

retrieved_chunks = retrieve_chunks(
    question,
    chunks,
    index
)
print("4. Semantic Search: SUCCESS")

# Step 5: Generate answer using Groq
answer = generate_answer(
    question,
    retrieved_chunks
)

print("\nGenerated Answer:")
print(answer)