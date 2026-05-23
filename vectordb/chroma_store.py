import chromadb

class ChromaStore:
    def __init__(self):
        # vectors are saved to disk
        client = chromadb.PersistentClient(
            path="./chroma_db"
        )

        self.collection = client.get_or_create_collection(
            "rag_demo"
        )

    def add(self, documents, embeddings):
        for i, doc in enumerate(documents):
            self.collection.add(
                ids=[str(i)],
                documents=[doc],
                embeddings=[embeddings[i].tolist()]
            )

    def search(self, query_embedding, n_results=3):
        return self.collection.query(
            query_embeddings=query_embedding.tolist(),
            n_results=n_results
        )