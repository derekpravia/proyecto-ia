import chromadb

client = chromadb.PersistentClient(
    path="./chroma"
)

collection = client.get_or_create_collection(
    "documents"
)
def add_chunk(id, text, embedding, source):

    collection.add(
        ids=[id],
        documents=[text],
        embeddings=[embedding],
        metadatas=[{
            "source": source
        }]
    )

def search(question_embedding, k=20):

    result = collection.query(
        query_embeddings=[question_embedding],
        n_results=k
    )

    return result