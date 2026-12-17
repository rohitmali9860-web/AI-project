"""Runnable CLI demo showcasing AI Workflow Engine on a multi-stage data pipeline."""
from __future__ import annotations

from .executor import WorkflowEngine
from .models import TaskNode


def build_demo_engine() -> WorkflowEngine:
    engine = WorkflowEngine()
    engine.register(
        TaskNode(
            name="ingest_barcodes",
            fn=lambda ctx: [code.strip() for code in ctx.get("raw_codes", ["012345678905", "4006381333931"])],
            cache_ttl_seconds=60.0,
            description="Normalize incoming barcode list",
        )
    )
    engine.register(
        TaskNode(
            name="validate_lengths",
            dependencies=["ingest_barcodes"],
            fn=lambda ctx: [c for c in ctx["ingest_barcodes"] if len(c) in (8, 12, 13, 14)],
            description="Filter valid GTIN lengths",
        )
    )
    engine.register(
        TaskNode(
            name="summarize",
            dependencies=["validate_lengths"],
            fn=lambda ctx: {
                "valid_count": len(ctx["validate_lengths"]),
                "codes": ctx["validate_lengths"],
            },
            description="Produce pipeline summary payload",
        )
    )
    return engine


def main() -> int:
    engine = build_demo_engine()
    report = engine.run()
    print(f"Pipeline succeeded={report.succeeded} order={report.execution_order}")
    print(f"Summary={report.results['summarize'].output}")
    return 0 if report.succeeded else 1


if __name__ == "__main__":
    raise SystemExit(main())
