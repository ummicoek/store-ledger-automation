from __future__ import annotations

from pathlib import Path

from store_ledger.ledger import add_transaction, load_ledger, DATA_DIR


def test_add_transaction(tmp_path: Path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    record = add_transaction(
        store="Toko Amin",
        tx_type="income",
        category="sales",
        amount=100000,
        currency="IDR",
        note="Penjualan pagi",
        tx_date="2026-06-01",
        source="manual",
    )
    assert record["store"] == "Toko Amin"
    rows = load_ledger("Toko Amin")
    assert len(rows) == 1
    assert rows[0]["amount"] == 100000


def test_export_structure(tmp_path: Path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    add_transaction("Toko Amin", "expense", "supplies", 45000, "IDR", "Kertas", "2026-06-01", "manual")
    rows = load_ledger("Toko Amin")
    assert rows[0]["type"] == "expense"
