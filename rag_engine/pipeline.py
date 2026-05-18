"""End-to-end orchestration for the local RAG assessment."""

from __future__ import annotations

import json
from pathlib import Path

from .dataset import BENCHMARK_QUERIES, TECHNICAL_PARAGRAPHS
from .embedding import MockTextEmbeddingModel
from .generative import MockGenerativeModel
from .retrieval import RetrievalService
from .storage import ChromaVectorStore


class ContextAwareRetrievalEngine:
    def __init__(
        self,
        chunks: list[str] | None = None,
        embedding_model: MockTextEmbeddingModel | None = None,
        query_rewriter: MockGenerativeModel | None = None,
        vector_store: ChromaVectorStore | None = None,
    ) -> None:
        self.chunks = chunks or list(TECHNICAL_PARAGRAPHS)
        self.embedding_model = embedding_model or MockTextEmbeddingModel.from_pretrained(
            "textembedding-gecko-mock"
        )
        self.query_rewriter = query_rewriter or MockGenerativeModel("gemini-query-expander-mock")
        self.vector_store = vector_store or ChromaVectorStore()
        self.retrieval_service = RetrievalService(
            embedding_model=self.embedding_model,
            vector_store=self.vector_store,
            query_rewriter=self.query_rewriter,
        )

    def ingest(self) -> None:
        self.embedding_model.fit(self.chunks)
        embeddings = self.embedding_model.embed(self.chunks)
        self.vector_store.add(self.chunks, embeddings)

    def compare_strategies(self, queries: list[str] | None = None, top_k: int = 3) -> list[dict]:
        if queries is None:
            queries = list(BENCHMARK_QUERIES)
        comparisons: list[dict] = []
        for query in queries:
            raw_results = self.retrieval_service.raw_vector_search(query, top_k=top_k)
            expanded_query, enhanced_results = self.retrieval_service.ai_enhanced_search(
                query,
                top_k=top_k,
            )
            comparisons.append(
                {
                    "input_query": query,
                    "result_a": {
                        "strategy": "Raw Vector Search",
                        "top_chunks": raw_results,
                    },
                    "result_b": {
                        "strategy": "AI-Enhanced Retrieval",
                        "rewritten_query": expanded_query,
                        "top_chunks": enhanced_results,
                    },
                }
            )
        return comparisons

    def benchmark_payload(self) -> dict:
        return {
            "similarity_metric": "cosine",
            "dataset_size": len(self.chunks),
            "comparisons": self.compare_strategies(),
        }

    def render_console_report(self) -> str:
        comparisons = self.compare_strategies()
        lines = ["Retrieval Strategy Comparison", ""]
        for index, item in enumerate(comparisons, start=1):
            lines.append(f"Query {index}: {item['input_query']}")
            lines.append("Result A: Top 3 chunks via direct embedding")
            for rank, chunk in enumerate(item["result_a"]["top_chunks"], start=1):
                lines.append(
                    f"  {rank}. chunk_id={chunk['chunk_id']} score={chunk['score']:.4f} text={chunk['text']}"
                )
            lines.append(
                f"Result B: Top 3 chunks after query rewrite -> {item['result_b']['rewritten_query']}"
            )
            for rank, chunk in enumerate(item["result_b"]["top_chunks"], start=1):
                lines.append(
                    f"  {rank}. chunk_id={chunk['chunk_id']} score={chunk['score']:.4f} text={chunk['text']}"
                )
            lines.append("")
        return "\n".join(lines)

    def render_benchmark_markdown(self) -> str:
        payload = self.benchmark_payload()
        json_block = json.dumps(payload, indent=2)
        return "\n".join(
            [
                "# Retrieval Benchmark",
                "",
                "## Strategy Comparison",
                "",
                "```json",
                json_block,
                "```",
                "",
                "## Similarity Metric Choice",
                "",
                "Cosine similarity is used because these local semantic vectors are sparse and",
                "direction matters more than raw magnitude when ranking similar chunks.",
                "",
                "## Vertex AI Vector Search Migration",
                "",
                "1. Replace `MockTextEmbeddingModel` with Vertex AI text embeddings.",
                "2. Persist chunk ids, text, and metadata in a production data store.",
                "3. Upsert vectors into Vertex AI Vector Search (Matching Engine).",
                "4. Swap the ChromaDB query call with a Matching Engine nearest-neighbor query.",
                "5. Replace the mock query rewriter with a managed Vertex AI generative model.",
                "",
            ]
        )

    def write_benchmark_report(self, output_path: str | Path) -> Path:
        path = Path(output_path)
        path.write_text(self.render_benchmark_markdown(), encoding="utf-8")
        return path
