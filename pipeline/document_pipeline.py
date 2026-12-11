from vector_search.faiss_index import FAISSVectorStore
import os
from embeddings.ollama_embeddings import EmbeddingProvider
from storage.s3_storage import download_document
from documents.chunking import chunk_text


def process_document(object_key, download_path, storage_type="s3"):
    """Read a document from local storage or download it from S3."""

    if storage_type == "s3":
        download_document(object_key, download_path)

    elif storage_type == "local":
        download_path = object_key

    else:
        raise ValueError("storage_type must be 's3' or 'local'")

    # Read document content
    with open(download_path, "r", encoding="utf-8") as file:
        document_text = file.read()

    # Generate chunks
    chunks = chunk_text(
        document_text,
        chunk_size=800,
        overlap=100
    )

    print("\nDocument processing completed!")
    print("Document:", os.path.basename(download_path))
    print("Storage type:", storage_type)
    print("Total chunks:", len(chunks))

    return chunks

def index_document_chunks(chunk_records, embeddings):
    """Store document chunks, embeddings and metadata in FAISS."""

    if not chunk_records:
        raise ValueError("No document chunks available")

    if len(chunk_records) != len(embeddings):
        raise ValueError("Chunks and embeddings count must match")

    dimension = len(embeddings[0])

    vector_store = FAISSVectorStore(dimension=dimension)

    vector_store.add_vectors(embeddings, chunk_records)

    print("\nFAISS indexing completed!")
    print("Indexed chunks:", len(chunk_records))
    print("Vector dimension:", dimension)

    return vector_store

def build_vector_index(chunk_records, embedding_provider):
    """Generate embeddings and create a FAISS index."""

    if not chunk_records:
        raise ValueError("No chunks available for indexing")

    texts = [record["text"] for record in chunk_records]

    embeddings = embedding_provider.embed_documents(texts)

    return index_document_chunks(chunk_records, embeddings)


def search_documents(query, vector_store, embedding_provider, top_k=3):
    """Search documents and return matching chunks with metadata."""

    if not query.strip():
        raise ValueError("Search query cannot be empty")

    query_embedding = embedding_provider.embed_query(query)

    results = vector_store.search(
        query_embedding,
        top_k=top_k
    )

    print("\n--- Semantic Search Results ---")

    for index, result in enumerate(results, start=1):
        print(f"\nResult {index}")
        print("Distance:", result["distance"])
        print("Chunk:", result["chunk"])
        print("Metadata:", result["metadata"])

    return results


def create_document_metadata(
    tenant,
    domain,
    doc_id,
    object_key,
    chunks
):
    """Create metadata for a processed document."""

    metadata = {
        "tenant": tenant,
        "domain": domain,
        "doc_id": doc_id,
        "object_key": object_key,
        "total_chunks": len(chunks),
        "chunk_ids": [
            f"{doc_id}_chunk_{index}"
            for index in range(1, len(chunks) + 1)
        ]
    }

    return metadata

def attach_chunk_metadata(chunks, metadata):
    """Attach document metadata to individual chunks."""

    chunk_records = []

    for index, chunk in enumerate(chunks, start=1):
        record = {
            "chunk_id": f"{metadata['doc_id']}_chunk_{index}",
            "tenant": metadata["tenant"],
            "domain": metadata["domain"],
            "doc_id": metadata["doc_id"],
            "text": chunk
        }

        chunk_records.append(record)

    print("\nChunk metadata attached:", len(chunk_records))

    return chunk_records


if __name__ == "__main__":

    from embeddings.sentence_transformer_embeddings import SentenceTransformerEmbeddingProvider

    # Step 1: Download and process document
    object_key = "documents/sample.txt"
    download_path = "documents/pipeline_sample.txt"

    chunks = process_document(
        object_key,
        download_path,
        storage_type="local"
    )

    if not chunks:
        raise ValueError("No chunks generated from document")

    # Step 2: Create document metadata
    metadata = create_document_metadata(
        tenant="tenant_001",
        domain="internship",
        doc_id="doc_001",
        object_key=object_key,
        chunks=chunks
    )

    # Step 3: Attach metadata to chunks
    chunk_records = attach_chunk_metadata(chunks, metadata)

    print("\n--- Chunk Records ---")
    for record in chunk_records:
        print(record)

    print("\n--- Document Metadata ---")
    print(metadata)

    # Step 4: Generate mock embeddings
    embedding_provider = SentenceTransformerEmbeddingProvider()

    # Step 5: Build FAISS index
    vector_store = build_vector_index(
        chunk_records,
        embedding_provider
    )

    # Step 6: Search document chunks
    search_query = input("\nEnter your search query: ")

    search_documents(
        query=search_query,
        vector_store=vector_store,
        embedding_provider=embedding_provider,
        top_k=min(3, len(chunk_records))
    )
