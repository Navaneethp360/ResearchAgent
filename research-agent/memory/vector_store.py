import chromadb


class VectorStore:

    def __init__(self):
        # 🔹 Persistent DB (recommended)
        self.client = chromadb.Client(
            chromadb.config.Settings(
                persist_directory="./chroma_db"
            )
        )

        self.collection = self.client.get_or_create_collection(
            name="research_memory"
        )

    # ➕ Add data to memory
    def add(self, query, content):
        try:
            self.collection.add(
                documents=[content],
                metadatas=[{"query": query}],
                ids=[str(hash(query + content))]
            )
        except Exception:
            # Avoid crashes if duplicate IDs happen
            pass

    # 🔍 Search memory
    def search(self, query, k=3):
        try:
            results = self.collection.query(
                query_texts=[query],
                n_results=k
            )

            return results.get("documents", [[]])[0]

        except Exception:
            return []

    # 🗑️ Clear all memory
    def clear(self):
        self.client.delete_collection(name="research_memory")
        self.collection = self.client.get_or_create_collection(
            name="research_memory"
        )
