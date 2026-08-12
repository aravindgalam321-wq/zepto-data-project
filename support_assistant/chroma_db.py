"""
Module 3 - Support Assistant
File: chroma_db.py

Loads the 8 Zepto policy documents,
creates local embeddings using all-MiniLM-L6-v2,
and stores them in a persistent ChromaDB collection.
"""

from pathlib import Path

import chromadb

from embeddings import embed_texts, embed_text


# ============================================================
# PATH CONFIGURATION
# ============================================================

BASE_DIR = Path(__file__).resolve().parent

DOCS_DIR = BASE_DIR / "docs"

CHROMA_DIR = BASE_DIR / "chroma_db"

COLLECTION_NAME = "zepto_support_policies"


# ============================================================
# CHROMADB CLIENT
# ============================================================

def get_client():
    """
    Create and return a persistent ChromaDB client.
    """

    client = chromadb.PersistentClient(
        path=str(CHROMA_DIR)
    )

    return client


# ============================================================
# CHROMADB COLLECTION
# ============================================================

def get_collection():
    """
    Return the Zepto support policy collection.
    """

    client = get_client()

    collection = client.get_or_create_collection(
        name=COLLECTION_NAME,
        metadata={
            "hnsw:space": "cosine"
        }
    )

    return collection


# ============================================================
# SAFE TEXT READER
# ============================================================

def read_document(file_path: Path):
    """
    Read a text file safely.

    The assignment documents may contain Windows-specific
    dash characters, so this function first tries UTF-8
    and falls back to Windows cp1252 encoding if needed.
    """

    try:
        return file_path.read_text(
            encoding="utf-8"
        ).strip()

    except UnicodeDecodeError:
        return file_path.read_text(
            encoding="cp1252"
        ).strip()


# ============================================================
# LOAD EXACT 8 DOCUMENTS
# ============================================================

def load_documents():
    """
    Load exactly doc_01.txt to doc_08.txt.

    Returns:
        ids
        documents
        metadatas
    """

    ids = []
    documents = []
    metadatas = []

    for number in range(1, 9):

        file_name = f"doc_{number:02d}.txt"

        file_path = DOCS_DIR / file_name

        if not file_path.exists():
            raise FileNotFoundError(
                f"Required document not found: {file_name}"
            )

        text = read_document(
            file_path
        )

        doc_id = f"doc_{number:02d}"

        ids.append(
            doc_id
        )

        documents.append(
            text
        )

        metadatas.append(
            {
                "source": file_name,
                "document_id": doc_id
            }
        )

    return ids, documents, metadatas


# ============================================================
# BUILD VECTOR INDEX
# ============================================================

def build_index():
    """
    Embed all 8 support documents and store them in ChromaDB.
    """

    collection = get_collection()

    ids, documents, metadatas = load_documents()

    print("=" * 60)
    print("MODULE 3 - CHROMADB INGESTION")
    print("=" * 60)

    print("\nDocuments found:")
    print(len(documents))

    if len(documents) != 8:
        raise ValueError(
            f"Expected exactly 8 documents, found {len(documents)}"
        )

    print("\nCreating embeddings...")

    embeddings = embed_texts(
        documents
    )

    print("Embeddings created successfully.")

    collection.upsert(
        ids=ids,
        documents=documents,
        embeddings=embeddings,
        metadatas=metadatas
    )

    print("\nChromaDB index created successfully.")

    print("\nCollection name:")
    print(COLLECTION_NAME)

    print("\nCollection count:")
    print(collection.count())


# ============================================================
# RETRIEVAL FUNCTION
# ============================================================

def search_documents(
    query: str,
    top_k: int = 3
):
    """
    Retrieve the top-k most similar policy documents
    using cosine similarity.
    """

    collection = get_collection()

    query_embedding = embed_text(
        query
    )

    results = collection.query(
        query_embeddings=[
            query_embedding
        ],
        n_results=top_k,
        include=[
            "documents",
            "metadatas",
            "distances"
        ]
    )

    return results


# ============================================================
# DISPLAY RETRIEVAL RESULTS
# ============================================================

def print_results(results):
    """
    Pretty-print ChromaDB retrieval results.
    """

    print("\n" + "=" * 60)
    print("TOP RETRIEVAL RESULTS")
    print("=" * 60)

    ids = results["ids"][0]

    documents = results["documents"][0]

    metadatas = results["metadatas"][0]

    distances = results["distances"][0]

    for index in range(
        len(ids)
    ):

        print(
            f"\nResult {index + 1}"
        )

        print(
            "ID:",
            ids[index]
        )

        print(
            "Source:",
            metadatas[index]["source"]
        )

        print(
            "Distance:",
            round(
                distances[index],
                4
            )
        )

        print(
            "Text:"
        )

        print(
            documents[index][:250]
        )


# ============================================================
# MAIN TEST
# ============================================================

if __name__ == "__main__":

    # Build / update the vector database
    build_index()

    # Test retrieval using a delivery-policy question
    test_query = (
        "What is the Zepto delivery fee?"
    )

    print("\nTest Query:")
    print(test_query)

    results = search_documents(
        test_query,
        top_k=3
    )

    print_results(
        results
    )