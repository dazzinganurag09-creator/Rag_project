"""Retrieval strategies for the assessment benchmark."""

from __future__ import annotations

from dataclasses import asdict

from .embedding import MockTextEmbeddingModel
from .generative import MockGenerativeModel
from .storage import ChromaVectorStore


class RetrievalService:
    def __init__(
        self,
        embedding_model: MockTextEmbeddingModel,
        vector_store: ChromaVectorStore,
        query_rewriter: MockGenerativeModel,
    ) -> None:
        self.embedding_model = embedding_model
        self.vector_store = vector_store
        self.query_rewriter = query_rewriter

    def raw_vector_search(self, query: str, top_k: int = 3) -> list[dict]:
        embedding = self.embedding_model.embed([query])[0]
        return [asdict(chunk) for chunk in self.vector_store.search(embedding, top_k=top_k)]

    def ai_enhanced_search(self, query: str, top_k: int = 3) -> tuple[str, list[dict]]:
        rewritten_query = self.query_rewriter.generate_content(query).text
        results = self.raw_vector_search(rewritten_query, top_k=top_k)
        return rewritten_query, results
