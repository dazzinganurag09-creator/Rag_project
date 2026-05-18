from pathlib import Path
from unittest.mock import MagicMock

from rag_engine.pipeline import ContextAwareRetrievalEngine

def test_ingest_and_compare_strategies_returns_three_queries():
    engine = ContextAwareRetrievalEngine()
    engine.ingest()

    comparisons = engine.compare_strategies()

    assert len(comparisons) == 3
    assert all(len(item["result_a"]["top_chunks"]) == 3 for item in comparisons)
    assert all(len(item["result_b"]["top_chunks"]) == 3 for item in comparisons)


def test_query_expansion_changes_peak_load_results():
    engine = ContextAwareRetrievalEngine()
    engine.ingest()

    comparison = engine.compare_strategies(["How does the system handle peak load?"])[0]

    raw_top_score = comparison["result_a"]["top_chunks"][0]["score"]
    enhanced_top_score = comparison["result_b"]["top_chunks"][0]["score"]
    raw_second_chunk = comparison["result_a"]["top_chunks"][1]["chunk_id"]
    enhanced_second_chunk = comparison["result_b"]["top_chunks"][1]["chunk_id"]

    assert comparison["result_b"]["rewritten_query"] != comparison["input_query"]
    assert enhanced_top_score > raw_top_score
    assert raw_second_chunk != enhanced_second_chunk


def test_pipeline_uses_mocked_vertex_ai_style_models():
    engine = ContextAwareRetrievalEngine()
    engine.ingest()

    engine.query_rewriter.generate_content = MagicMock(
        return_value=type("Response", (), {"text": "blue-green deployment canary rollback"})()
    )

    comparison = engine.compare_strategies(
        ["What makes deployments safe when releasing a new version?"]
    )[0]

    engine.query_rewriter.generate_content.assert_called_once()
    assert comparison["result_b"]["rewritten_query"] == "blue-green deployment canary rollback"


def test_benchmark_report_is_written(tmp_path: Path):
    engine = ContextAwareRetrievalEngine()
    engine.ingest()

    output_path = tmp_path / "retrieval_benchmark.md"
    engine.write_benchmark_report(output_path)

    assert output_path.exists()
    assert "Strategy Comparison" in output_path.read_text(encoding="utf-8")
