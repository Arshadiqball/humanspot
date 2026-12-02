"""humanspot — send a person only the items the judges split on."""
from __future__ import annotations


def queue(items: list[dict]) -> list[dict]:
    chosen = []
    for item in items:
        if "id" not in item or "judge_a" not in item or "judge_b" not in item:
            raise ValueError("id, judge_a, and judge_b required")
        if item["judge_a"] != item["judge_b"]:
            chosen.append(item)
    return chosen
