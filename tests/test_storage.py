from rag_engine.storage import ChromaVectorStore


def test_chroma_vector_store_ranks_by_cosine_similarity():
    store = ChromaVectorStore(collection_name="test-storage")
    texts = ["alpha beta", "gamma delta", "beta gamma"]
    embeddings = [
        [1.0, 0.0],
        [0.0, 1.0],
        [0.7, 0.7],
    ]
    store.add(texts, embeddings)

    results = store.search([1.0, 0.0], top_k=2)

    assert results[0].text == "alpha beta"
    assert len(results) == 2
