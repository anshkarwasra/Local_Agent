

def index_directory(path: str, collection: str):
    for file in walk(path, extensions=[".cpp", ".h", ".py"]):
        chunks = chunk_by_function_or_class(file)   # AST-aware chunking beats naive line-splitting for code
        embeddings = embed_batch(chunks, model="nomic-embed-text")
        vector_store.upsert(collection, chunks, embeddings, metadata={"file": file})