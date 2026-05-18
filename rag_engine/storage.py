"""ChromaDB-backed vector storage."""

from __future__ import annotations

from dataclasses import dataclass
from uuid import uuid4

import chromadb


@dataclass
class RetrievedChunk:
    chunk_id: int
    text: str
    score: float


class ChromaVectorStore:
    """Stores embeddings in a local ChromaDB collection."""

    def __init__(self, collection_name: str | None = None) -> None:
        self._client = chromadb.EphemeralClient()
        self._collection = self._client.get_or_create_collection(
            name=collection_name or f"rag-{uuid4().hex}",
            metadata={"hnsw:space": "cosine"},
        )
        self._texts_by_id: dict[str, str] = {}

    def add(self, texts: list[str], embeddings: list[list[float]]) -> None:
        if len(texts) != len(embeddings):
            raise ValueError("texts and embeddings must have the same length")
        ids = [str(index) for index in range(len(texts))]
        self._texts_by_id = {doc_id: text for doc_id, text in zip(ids, texts)}
        self._collection.upsert(
            ids=ids,
            documents=texts,
            embeddings=embeddings,
        )

    def search(self, query_embedding: list[float], top_k: int = 3) -> list[RetrievedChunk]:
        if not self._texts_by_id:
            raise RuntimeError("Vector store is empty. Ingest data before searching.")
        result = self._collection.query(
            query_embeddings=[query_embedding],
            n_results=top_k,
            include=["documents", "distances"],
        )
        ids = result["ids"][0]
        documents = result["documents"][0]
        distances = result["distances"][0]
        return [
            RetrievedChunk(
                chunk_id=int(doc_id),
                text=document,
                score=float(1.0 - distance),
            )
            for doc_id, document, distance in zip(ids, documents, distances)
        ]
