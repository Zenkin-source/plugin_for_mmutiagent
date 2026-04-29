#!/usr/bin/env python3
"""
Model Router: Selects the optimal model based on task type and complexity.

Usage: python3 model-router.py <task-type> [complexity]

Task types: generation, analysis, optimization, review, testing, docs, simple
Complexity: low, medium, high (default: medium)
"""

import sys


def get_model(task_type: str, complexity: str = "medium") -> str:
    """Return the recommended model for the given task type and complexity."""

    model_map = {
        "generation": {
            "low": "deepseek-v4-pro",
            "medium": "deepseek-v4-pro",
            "high": "deepseek-v4-pro",
        },
        "testing": {
            "low": "glm-5.1",
            "medium": "deepseek-v4-pro",
            "high": "deepseek-v4-pro",
        },
        "docs": {
            "low": "glm-4.6v",
            "medium": "deepseek-v4-pro",
            "high": "deepseek-v4-pro",
        },
        "analysis": {
            "low": "glm-5.1",
            "medium": "glm-5.1",
            "high": "glm-5.1",
        },
        "review": {
            "low": "glm-5.1",
            "medium": "glm-5.1",
            "high": "glm-5.1",
        },
        "optimization": {
            "low": "glm-5.1",
            "medium": "glm-5.1",
            "high": "glm-5.1",
        },
        "simple": {
            "low": "glm-4.6v",
            "medium": "glm-4.6v",
            "high": "deepseek-v4-pro",
        },
    }

    task = model_map.get(task_type, model_map["simple"])
    return task.get(complexity, task["medium"])


def main():
    if len(sys.argv) < 2:
        print("deepseek-v4-pro")  # default fallback
        return

    task_type = sys.argv[1]
    complexity = sys.argv[2] if len(sys.argv) > 2 else "medium"
    print(get_model(task_type, complexity))


if __name__ == "__main__":
    main()
