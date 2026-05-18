"""Dataset used by the local RAG benchmark."""

TECHNICAL_PARAGRAPHS = [
    (
        "The platform absorbs sudden traffic spikes by using autoscaling groups behind a "
        "load balancer. When CPU usage, request latency, or queue depth rise past safe "
        "thresholds, additional application replicas are started automatically so surge "
        "traffic is spread horizontally instead of overloading a single node."
    ),
    (
        "Incoming jobs are buffered through a durable message queue that provides "
        "backpressure during heavy demand. Workers pull from the queue at a controlled rate, "
        "which keeps the API responsive even when downstream services slow down or when batch "
        "traffic arrives in bursts."
    ),
    (
        "The service reduces database pressure through a two-layer caching strategy. Hot "
        "results are stored in Redis for millisecond reads, while an application-side cache "
        "prevents repeated calls for identical configuration lookups and feature flags."
    ),
    (
        "Production deployments use blue-green and canary release patterns. A new version is "
        "rolled out to a small slice of traffic first, health checks are monitored, and "
        "automatic rollback is triggered if error rates or latency regress beyond the release "
        "policy."
    ),
    (
        "The observability stack combines structured logs, distributed tracing, metrics, and "
        "alerting dashboards. Engineers correlate trace spans with service-level indicators to "
        "diagnose production failures quickly and understand where requests spend time."
    ),
    (
        "Security controls rely on short-lived service credentials, role-based access, and "
        "envelope encryption for sensitive data. Audit logs record who accessed protected "
        "resources so compliance reviews can verify policy enforcement."
    ),
    (
        "A nightly data pipeline validates source files with schema checks before loading them "
        "into analytics tables. Failed records are quarantined for review, which protects "
        "reporting jobs from corrupt inputs and preserves downstream data quality."
    ),
    (
        "The search subsystem stores dense embeddings for every document chunk and compares "
        "them with cosine similarity. Metadata filters narrow the candidate set before ranking, "
        "which improves retrieval precision when users search within a product area or time "
        "range."
    ),
]

BENCHMARK_QUERIES = [
    "How does the system handle peak load?",
    "What makes deployments safe when releasing a new version?",
    "How can engineers find the root cause of incidents faster?",
]
