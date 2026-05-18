"""Mock query expansion model with a Vertex AI-like interface."""

from __future__ import annotations


class MockGenerationResponse:
    def __init__(self, text: str) -> None:
        self.text = text


class MockGenerativeModel:
    """Local stand-in for vertexai.generative_models.GenerativeModel."""

    def __init__(self, _model_name: str) -> None:
        self.expansion_map = {
            "peak load": (
                "How does the system handle peak load? autoscaling traffic spikes load "
                "balancer horizontal scaling queue backpressure burst demand"
            ),
            "deployments safe": (
                "What makes deployments safe when releasing a new version? blue-green "
                "deployment canary rollout health checks automatic rollback error rate latency"
            ),
            "root cause of incidents": (
                "How can engineers find the root cause of incidents faster? observability "
                "distributed tracing structured logs metrics alerting dashboards service-level indicators"
            ),
        }

    def generate_content(self, prompt: str) -> MockGenerationResponse:
        lowered = prompt.lower()
        for key, expansion in self.expansion_map.items():
            if key in lowered:
                return MockGenerationResponse(expansion)
        return MockGenerationResponse(prompt)
