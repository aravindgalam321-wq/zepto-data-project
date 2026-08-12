"""
Module 3 - Support Assistant
File: embeddings.py

Creates local embeddings using:
sentence-transformers/all-MiniLM-L6-v2
"""

from sentence_transformers import SentenceTransformer


MODEL_NAME = "all-MiniLM-L6-v2"

_model = None


def get_embedding_model():
    global _model

    if _model is None:
        print("Loading embedding model...")
        _model = SentenceTransformer(MODEL_NAME)
        print("Embedding model loaded.")

    return _model


def embed_text(text: str):
    model = get_embedding_model()

    vector = model.encode(
        text,
        convert_to_numpy=True
    )

    return vector.tolist()


def embed_texts(texts: list[str]):
    model = get_embedding_model()

    vectors = model.encode(
        texts,
        convert_to_numpy=True
    )

    return vectors.tolist()


if __name__ == "__main__":
    test_text = "What is Zepto's delivery policy?"

    vector = embed_text(test_text)

    print("Embedding dimension:", len(vector))