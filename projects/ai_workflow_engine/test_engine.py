"""Comprehensive unit test suite for AI Workflow Engine."""
from __future__ import annotations

import unittest

from projects.ai_workflow_engine import (
    CircuitBreaker,
    CycleDetectedError,
    EventBus,
    MissingDependencyError,
    ResultCache,
    RetryPolicy,
    TaskNode,
    TaskStatus,
    WorkflowDAG,
    WorkflowEngine,
)
from projects.ai_workflow_engine.cli import build_demo_engine


class TestWorkflowDAG(unittest.TestCase):
    def test_topological_sort_and_stages(self) -> None:
        dag = WorkflowDAG()
        dag.add_node(TaskNode("a", lambda _: 1))
        dag.add_node(TaskNode("b", lambda _: 2, dependencies=["a"]))
        dag.add_node(TaskNode("c", lambda _: 3, dependencies=["a"]))
        dag.add_node(TaskNode("d", lambda _: 4, dependencies=["b", "c"]))

        self.assertEqual(dag.topological_sort(), ["a", "b", "c", "d"])
        self.assertEqual(dag.execution_stages(), [["a"], ["b", "c"], ["d"]])

    def test_cycle_detection(self) -> None:
        dag = WorkflowDAG()
        dag.add_node(TaskNode("x", lambda _: 1, dependencies=["y"]))
        dag.add_node(TaskNode("y", lambda _: 2, dependencies=["x"]))
        with self.assertRaises(CycleDetectedError):
            dag.topological_sort()

    def test_missing_dependency(self) -> None:
        dag = WorkflowDAG()
        dag.add_node(TaskNode("only", lambda _: 1, dependencies=["ghost"]))
        with self.assertRaises(MissingDependencyError):
            dag.topological_sort()


class TestWorkflowEngine(unittest.TestCase):
    def test_retries_and_recovery(self) -> None:
        attempts = {"n": 0}

        def flaky(_):
            attempts["n"] += 1
            if attempts["n"] < 3:
                raise RuntimeError("transient error")
            return "recovered"

        engine = WorkflowEngine()
        engine.register(TaskNode("flaky", flaky, retry_policy=RetryPolicy(max_attempts=3)))
        report = engine.run()

        self.assertTrue(report.succeeded)
        self.assertEqual(report.results["flaky"].output, "recovered")
        self.assertEqual(report.results["flaky"].attempts, 3)

    def test_downstream_skipped_on_failure(self) -> None:
        engine = WorkflowEngine()
        engine.register(TaskNode("bad", lambda _: (_ for _ in ()).throw(ValueError("boom")), retry_policy=RetryPolicy(max_attempts=1)))
        engine.register(TaskNode("after", lambda ctx: ctx["bad"], dependencies=["bad"]))
        report = engine.run()

        self.assertFalse(report.succeeded)
        self.assertEqual(report.results["bad"].status, TaskStatus.FAILED)
        self.assertEqual(report.results["after"].status, TaskStatus.SKIPPED)

    def test_result_caching_and_ttl(self) -> None:
        now = {"t": 100.0}
        cache = ResultCache(clock=lambda: now["t"])
        calls = {"count": 0}

        def expensive(_):
            calls["count"] += 1
            return calls["count"] * 10

        engine = WorkflowEngine(cache=cache)
        engine.register(TaskNode("calc", expensive, cache_ttl_seconds=30.0))

        first = engine.run()
        second = engine.run()
        now["t"] += 45.0
        third = engine.run()

        self.assertEqual(first.results["calc"].output, 10)
        self.assertEqual(second.results["calc"].status, TaskStatus.CACHED)
        self.assertEqual(second.results["calc"].output, 10)
        self.assertEqual(third.results["calc"].output, 20)
        self.assertEqual(calls["count"], 2)

    def test_event_bus_and_circuit_breaker(self) -> None:
        bus = EventBus()
        seen = []
        bus.subscribe("*", lambda name, _: seen.append(name))

        engine = build_demo_engine()
        engine.events = bus
        report = engine.run()

        self.assertTrue(report.succeeded)
        self.assertIn("pipeline.start", seen)
        self.assertIn("pipeline.complete", seen)

        breaker = CircuitBreaker(failure_threshold=2, recovery_seconds=60.0)
        self.assertFalse(breaker.is_open)
        breaker.record_failure()
        self.assertFalse(breaker.is_open)
        breaker.record_failure()
        self.assertTrue(breaker.is_open)
        breaker.record_success()
        self.assertFalse(breaker.is_open)


if __name__ == "__main__":
    unittest.main()
