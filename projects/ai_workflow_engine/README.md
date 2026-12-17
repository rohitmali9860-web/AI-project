# AI Workflow Engine (`projects/ai_workflow_engine`)

A zero-dependency Python DAG task orchestrator created for the **December 17, 2026 Century Milestone (100+ Commits)**.

## Features
- **DAG Dependency Resolution (`dag.py`):** Kahn's topological sort, cycle detection, and parallel stage grouping.
- **Resilient Retries & Circuit Breaker (`retry.py`):** Exponential backoff and automatic failure short-circuiting.
- **SHA-256 TTL Result Cache (`cache.py`):** Memoizes deterministic task outputs with hit-rate telemetry.
- **Event Observability (`hooks.py`):** Pub/sub lifecycle events (`pipeline.start`, `task.start`, `task.cached`, `task.succeeded`, `task.failed`, `task.skipped`, `pipeline.complete`).

## Quick Start
```bash
python -m projects.ai_workflow_engine.cli
python -m unittest projects.ai_workflow_engine.test_engine
```
