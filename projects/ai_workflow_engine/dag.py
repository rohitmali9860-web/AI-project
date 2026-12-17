"""Directed Acyclic Graph (DAG) resolver with Kahn topological sorting and cycle detection."""
from __future__ import annotations

from collections import deque
from typing import Dict, List, Set

from .models import TaskNode


class CycleDetectedError(ValueError):
    """Raised when a cyclic dependency is found in a workflow graph."""


class MissingDependencyError(KeyError):
    """Raised when a task declares a dependency that does not exist in the workflow."""


class WorkflowDAG:
    """Validates and orders TaskNodes for deterministic dependency execution."""

    def __init__(self) -> None:
        self._nodes: Dict[str, TaskNode] = {}

    def add_node(self, node: TaskNode) -> None:
        if node.name in self._nodes:
            raise ValueError(f"Duplicate task name: {node.name}")
        self._nodes[node.name] = node

    def get_node(self, name: str) -> TaskNode:
        return self._nodes[name]

    def validate(self) -> None:
        for node in self._nodes.values():
            for dep in node.dependencies:
                if dep not in self._nodes:
                    raise MissingDependencyError(
                        f"Task '{node.name}' depends on unknown task '{dep}'"
                    )

    def topological_sort(self) -> List[str]:
        self.validate()
        in_degree: Dict[str, int] = {name: 0 for name in self._nodes}
        dependents: Dict[str, List[str]] = {name: [] for name in self._nodes}

        for name, node in self._nodes.items():
            for dep in node.dependencies:
                dependents[dep].append(name)
                in_degree[name] += 1

        ready = deque(sorted(n for n, deg in in_degree.items() if deg == 0))
        order: List[str] = []

        while ready:
            current = ready.popleft()
            order.append(current)
            for nxt in sorted(dependents[current]):
                in_degree[nxt] -= 1
                if in_degree[nxt] == 0:
                    ready.append(nxt)

        if len(order) != len(self._nodes):
            remaining: Set[str] = set(self._nodes) - set(order)
            raise CycleDetectedError(f"Cycle detected involving tasks: {sorted(remaining)}")

        return order

    def execution_stages(self) -> List[List[str]]:
        """Groups tasks into parallelizable dependency levels."""
        self.validate()
        in_degree: Dict[str, int] = {name: 0 for name in self._nodes}
        dependents: Dict[str, List[str]] = {name: [] for name in self._nodes}
        for name, node in self._nodes.items():
            for dep in node.dependencies:
                dependents[dep].append(name)
                in_degree[name] += 1

        stages: List[List[str]] = []
        current_level = sorted(n for n, deg in in_degree.items() if deg == 0)
        visited = 0

        while current_level:
            stages.append(current_level)
            visited += len(current_level)
            next_level: List[str] = []
            for node_name in current_level:
                for nxt in dependents[node_name]:
                    in_degree[nxt] -= 1
                    if in_degree[nxt] == 0:
                        next_level.append(nxt)
            current_level = sorted(next_level)

        if visited != len(self._nodes):
            raise CycleDetectedError("Cycle detected while computing execution stages")
        return stages
