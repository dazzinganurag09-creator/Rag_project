# Retrieval Benchmark

## Strategy Comparison

```json
{
  "similarity_metric": "cosine",
  "dataset_size": 8,
  "comparisons": [
    {
      "input_query": "How does the system handle peak load?",
      "result_a": {
        "strategy": "Raw Vector Search",
        "top_chunks": [
          {
            "chunk_id": 0,
            "text": "The platform absorbs sudden traffic spikes by using autoscaling groups behind a load balancer. When CPU usage, request latency, or queue depth rise past safe thresholds, additional application replicas are started automatically so surge traffic is spread horizontally instead of overloading a single node.",
            "score": 0.12360656261444092
          },
          {
            "chunk_id": 7,
            "text": "The search subsystem stores dense embeddings for every document chunk and compares them with cosine similarity. Metadata filters narrow the candidate set before ranking, which improves retrieval precision when users search within a product area or time range.",
            "score": 0.05302727222442627
          },
          {
            "chunk_id": 1,
            "text": "Incoming jobs are buffered through a durable message queue that provides backpressure during heavy demand. Workers pull from the queue at a controlled rate, which keeps the API responsive even when downstream services slow down or when batch traffic arrives in bursts.",
            "score": 0.050624310970306396
          }
        ]
      },
      "result_b": {
        "strategy": "AI-Enhanced Retrieval",
        "rewritten_query": "How does the system handle peak load? autoscaling traffic spikes load balancer horizontal scaling queue backpressure burst demand",
        "top_chunks": [
          {
            "chunk_id": 0,
            "text": "The platform absorbs sudden traffic spikes by using autoscaling groups behind a load balancer. When CPU usage, request latency, or queue depth rise past safe thresholds, additional application replicas are started automatically so surge traffic is spread horizontally instead of overloading a single node.",
            "score": 0.28168630599975586
          },
          {
            "chunk_id": 1,
            "text": "Incoming jobs are buffered through a durable message queue that provides backpressure during heavy demand. Workers pull from the queue at a controlled rate, which keeps the API responsive even when downstream services slow down or when batch traffic arrives in bursts.",
            "score": 0.14203709363937378
          },
          {
            "chunk_id": 3,
            "text": "Production deployments use blue-green and canary release patterns. A new version is rolled out to a small slice of traffic first, health checks are monitored, and automatic rollback is triggered if error rates or latency regress beyond the release policy.",
            "score": 0.02484947443008423
          }
        ]
      }
    },
    {
      "input_query": "What makes deployments safe when releasing a new version?",
      "result_a": {
        "strategy": "Raw Vector Search",
        "top_chunks": [
          {
            "chunk_id": 3,
            "text": "Production deployments use blue-green and canary release patterns. A new version is rolled out to a small slice of traffic first, health checks are monitored, and automatic rollback is triggered if error rates or latency regress beyond the release policy.",
            "score": 0.2400231957435608
          },
          {
            "chunk_id": 0,
            "text": "The platform absorbs sudden traffic spikes by using autoscaling groups behind a load balancer. When CPU usage, request latency, or queue depth rise past safe thresholds, additional application replicas are started automatically so surge traffic is spread horizontally instead of overloading a single node.",
            "score": 0.08592677116394043
          },
          {
            "chunk_id": 1,
            "text": "Incoming jobs are buffered through a durable message queue that provides backpressure during heavy demand. Workers pull from the queue at a controlled rate, which keeps the API responsive even when downstream services slow down or when batch traffic arrives in bursts.",
            "score": 0.06729245185852051
          }
        ]
      },
      "result_b": {
        "strategy": "AI-Enhanced Retrieval",
        "rewritten_query": "What makes deployments safe when releasing a new version? blue-green deployment canary rollout health checks automatic rollback error rate latency",
        "top_chunks": [
          {
            "chunk_id": 3,
            "text": "Production deployments use blue-green and canary release patterns. A new version is rolled out to a small slice of traffic first, health checks are monitored, and automatic rollback is triggered if error rates or latency regress beyond the release policy.",
            "score": 0.4384458661079407
          },
          {
            "chunk_id": 0,
            "text": "The platform absorbs sudden traffic spikes by using autoscaling groups behind a load balancer. When CPU usage, request latency, or queue depth rise past safe thresholds, additional application replicas are started automatically so surge traffic is spread horizontally instead of overloading a single node.",
            "score": 0.06879812479019165
          },
          {
            "chunk_id": 1,
            "text": "Incoming jobs are buffered through a durable message queue that provides backpressure during heavy demand. Workers pull from the queue at a controlled rate, which keeps the API responsive even when downstream services slow down or when batch traffic arrives in bursts.",
            "score": 0.06586629152297974
          }
        ]
      }
    },
    {
      "input_query": "How can engineers find the root cause of incidents faster?",
      "result_a": {
        "strategy": "Raw Vector Search",
        "top_chunks": [
          {
            "chunk_id": 4,
            "text": "The observability stack combines structured logs, distributed tracing, metrics, and alerting dashboards. Engineers correlate trace spans with service-level indicators to diagnose production failures quickly and understand where requests spend time.",
            "score": 0.09625238180160522
          },
          {
            "chunk_id": 5,
            "text": "Security controls rely on short-lived service credentials, role-based access, and envelope encryption for sensitive data. Audit logs record who accessed protected resources so compliance reviews can verify policy enforcement.",
            "score": 0.07643294334411621
          },
          {
            "chunk_id": 3,
            "text": "Production deployments use blue-green and canary release patterns. A new version is rolled out to a small slice of traffic first, health checks are monitored, and automatic rollback is triggered if error rates or latency regress beyond the release policy.",
            "score": 0.06294035911560059
          }
        ]
      },
      "result_b": {
        "strategy": "AI-Enhanced Retrieval",
        "rewritten_query": "How can engineers find the root cause of incidents faster? observability distributed tracing structured logs metrics alerting dashboards service-level indicators",
        "top_chunks": [
          {
            "chunk_id": 4,
            "text": "The observability stack combines structured logs, distributed tracing, metrics, and alerting dashboards. Engineers correlate trace spans with service-level indicators to diagnose production failures quickly and understand where requests spend time.",
            "score": 0.5113610625267029
          },
          {
            "chunk_id": 5,
            "text": "Security controls rely on short-lived service credentials, role-based access, and envelope encryption for sensitive data. Audit logs record who accessed protected resources so compliance reviews can verify policy enforcement.",
            "score": 0.0685461163520813
          },
          {
            "chunk_id": 3,
            "text": "Production deployments use blue-green and canary release patterns. A new version is rolled out to a small slice of traffic first, health checks are monitored, and automatic rollback is triggered if error rates or latency regress beyond the release policy.",
            "score": 0.02536451816558838
          }
        ]
      }
    }
  ]
}
```

## Similarity Metric Choice

Cosine similarity is used because these local semantic vectors are sparse and
direction matters more than raw magnitude when ranking similar chunks.

## Vertex AI Vector Search Migration

1. Replace `MockTextEmbeddingModel` with Vertex AI text embeddings.
2. Persist chunk ids, text, and metadata in a production data store.
3. Upsert vectors into Vertex AI Vector Search (Matching Engine).
4. Swap the ChromaDB query call with a Matching Engine nearest-neighbor query.
5. Replace the mock query rewriter with a managed Vertex AI generative model.
