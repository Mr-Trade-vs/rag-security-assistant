import chromadb

chroma_client = chromadb.EphemeralClient()
collection = chroma_client.create_collection(name="owasp", metadata={"hnsw:space": "cosine"})

# Pipeline provides the dictionary info filled and completly to do this method
# Dict have the following keys: 'id', 'url', 'title9, 'text_to_embed' and'embedding'.
def add_chunks(chunks_dict):
    for chunk in chunks_dict:
        collection.add(
            ids=chunk["id"], 
            documents=chunk["text_to_embed"], 
            embeddings=chunk["embedding"], 
            metadatas={
                'title': chunk["title"], 
                'url': chunk["url"], 
                'category_id': chunk["category_id"]
            }
        )

def query_similares(embedding, n):
    return collection.query(query_embeddings=embedding, n_results=n)
