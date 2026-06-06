from __future__ import annotations

import hashlib
import json
from datetime import datetime
from pathlib import Path

DATA_DIR = Path("data")


def ledger_path(store: str) -> Path:
    safe = store.strip().lower().replace(" ", "-")
    return DATA_DIR / f"{safe}.json"


def load_ledger(store: str) -> list[dict[str, str | float]]:
    path = ledger_path(store)
    if not path.exists():
        return []
    return json.loads(path.read_text())


def save_ledger(store: str, rows: list[dict[str, str | float]]) -> None:
    path = ledger_path(store)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(rows, indent=2, ensure_ascii=False) + "\n")


def make_record_id(store: str, tx_date: str, amount: float, tx_type: str) -> str:
    payload = f"{store}|{tx_date}|{amount}|{tx_type}|{datetime.utcnow().isoformat()}"
    return "txn-" + hashlib.sha256(payload.encode()).hexdigest()[:10]


def add_transaction(
    store: str,
    tx_type: str,
    category: str,
    amount: float,
    currency: str,
    note: str,
    tx_date: str,
    source: str,
) -> dict[str, str | float]:
    if amount < 0:
        raise ValueError("amount must be non-negative")
    if tx_type not in {"income", "expense"}:
        raise ValueError("tx_type must be income or expense")
    rows = load_ledger(store)
    record = {
        "date": tx_date,
        "store": store,
        "type": tx_type,
        "category": category,
        "amount": float(amount),
        "currency": currency,
        "note": note,
        "created_at": datetime.utcnow().isoformat(),
        "source": source,
        "record_id": make_record_id(store, tx_date, amount, tx_type),
    }
    rows.append(record)
    save_ledger(store, rows)
    return record
