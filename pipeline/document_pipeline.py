from vector_search.faiss_index import FAISSVectorStore
import os
from embeddings.ollama_embeddings import EmbeddingProvider
from storage.s3_storage import download_document
from documents.chunking import chunk_text


def process_document(object_key, download_path):
    """Download a document from S3 and split it into chunks."""

    # Step 1: Download document from object storage
    download_document(object_key, download_path)

    # Step 2: Read document content
    with open(download_path, "r", encoding="utf-8") as file:
        document_text = file.read()

    # Step 3: Generate chunks
    chunks = chunk_text(
        document_text,
        chunk_size=800,
        overlap=100
    )

    print("\nDocument processing completed!")
    print("Document:", os.path.basename(download_path))
    print("Total chunks:", len(chunks))

    return chunks

def index_document_chunks(chunks, embeddings):
    """Store document chunks and their embeddings in FAISS."""

    if not chunks:
        raise ValueError("No document chunks available")

    if len(chunks) != len(embeddings):
        raise ValueError("Chunks and embeddings count must match")

    dimension = len(embeddings[0])

    vector_store = FAISSVectorStore(dimension=dimension)

    vector_store.add_vectors(embeddings, chunks)

    print("\nFAISS indexing completed!")
    print("Indexed chunks:", len(chunks))
    print("Vector dimension:", dimension)

    return vector_store

def build_vector_index(chunks, embedding_provider):
    """Generate embeddings and create a FAISS index."""

    if not chunks:
        raise ValueError("No chunks available for indexing")

    # Generate embeddings for document chunks
    embeddings = embedding_provider.embed_documents(chunks)

    # Create FAISS index
    vector_store = index_document_chunks(
        chunks,
        embeddings
    )

    return vector_store

def search_documents(query, vector_store, embedding_provider, top_k=3):
    """Search indexed document chunks using a query embedding."""

    if not query.strip():
        raise ValueError("Search query cannot be empty")

    # Generate embedding for the user's question
    query_embedding = embedding_provider.embed_query(query)

    # Retrieve the most relevant chunks
    results = vector_store.search(
        query_embedding,
        top_k=top_k
    )

    print("\n--- Semantic Search Results ---")

    for index, result in enumerate(results, start=1):
        print(f"\nResult {index}")
        print("Distance:", result["distance"])
        print("Chunk:", result["chunk"])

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

    object_key = "tenant_001/internship/doc_001/sample.txt"

    download_path = "documents/pipeline_sample.txt"

    chunks = process_document(
        object_key,
        download_path
    )
    metadata = create_document_metadata(
    tenant="tenant_001",
    domain="internship",
    doc_id="doc_001",
    object_key=object_key,
    chunks=chunks
)
    chunk_records = attach_chunk_metadata(
    chunks,
    metadata
)

print("\n--- Chunk Records ---")

for record in chunk_records:
    print(record)
    print("\n--- Document Metadata ---")
    print(metadata)
    print("\n--- Generated Chunks ---")

    for index, chunk in enumerate(chunks, start=1):
        print(f"\nChunk {index}:")
        print(chunk[:200])