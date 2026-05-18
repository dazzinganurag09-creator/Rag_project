"""Runnable entrypoint for the assessment solution."""

from __future__ import annotations

import json
from pathlib import Path

from rag_engine import ContextAwareRetrievalEngine


def main() -> None:
    engine = ContextAwareRetrievalEngine()
    engine.ingest()

    print(engine.render_console_report())
    payload = engine.benchmark_payload()
    print(json.dumps(payload, indent=2))

    report_path = Path(__file__).with_name("retrieval_benchmark.md")
    engine.write_benchmark_report(report_path)


if __name__ == "__main__":
    main()
