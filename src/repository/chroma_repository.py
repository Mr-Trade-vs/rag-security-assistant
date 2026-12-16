import chromadb

chroma_client = chromadb.EphemeralClient()
collection = chroma_client.create_collection(name="owasp", metadata={"hnsw:space": "cosine"})

def add_chunks(chunks_dict):
    for chunk in chunks_dict:
        collection.add(
            ids=chunk["id"], 
            documents=chunk["text_to_embedde"], 
            embeddings=chunk["embedding"], 
            metadatas={
                'title': chunk["title"], 
                'url': chunk["url"], 
                'id': chunk["id"]
            }
        )

def query_similares(embedding, n):
    return collection.query(query_embeddings=embedding, n_results=n)
