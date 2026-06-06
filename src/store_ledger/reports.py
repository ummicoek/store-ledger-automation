from __future__ import annotations

from collections import defaultdict


def monthly_summary(rows: list[dict[str, str | float]], month: str | None = None) -> dict[str, dict[str, float]]:
    summary: dict[str, dict[str, float]] = defaultdict(lambda: {"income": 0.0, "expense": 0.0})
    for row in rows:
        key = str(row["date"])[:7]
        summary[key]["income" if row["type"] == "income" else "expense"] += float(row["amount"])
    if month:
        return {month: summary.get(month, {"income": 0.0, "expense": 0.0})}
    return dict(summary)
