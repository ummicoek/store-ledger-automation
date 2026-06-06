from __future__ import annotations

import argparse
from datetime import date
from pathlib import Path

from .ledger import add_transaction, load_ledger
from .reports import monthly_summary


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="store-ledger", description="Record and summarize store transactions.")
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("add", help="Add a transaction")
    p.add_argument("--store", required=True)
    p.add_argument("--type", required=True, choices=["income", "expense"])
    p.add_argument("--category", required=True)
    p.add_argument("--amount", required=True, type=float)
    p.add_argument("--currency", default="IDR")
    p.add_argument("--note", default="")
    p.add_argument("--date", default=None)
    p.add_argument("--source", default="manual")

    p = sub.add_parser("report", help="Show reports")
    p.add_argument("kind", choices=["monthly"])
    p.add_argument("--store", required=True)
    p.add_argument("--month", default=None, help="YYYY-MM")

    p = sub.add_parser("export", help="Export ledger to CSV")
    p.add_argument("--store", required=True)
    p.add_argument("--out", required=True)

    return parser


def main(argv: list[str] | None = None) -> None:
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.command == "add":
        tx_date = args.date or date.today().isoformat()
        record = add_transaction(
            store=args.store,
            tx_type=args.type,
            category=args.category,
            amount=args.amount,
            currency=args.currency,
            note=args.note,
            tx_date=tx_date,
            source=args.source,
        )
        print(f"Saved transaction {record['record_id']} for {record['store']}")
    elif args.command == "report":
        rows = load_ledger(args.store)
        summary = monthly_summary(rows, month=args.month)
        for month, values in summary.items():
            income, expense = values["income"], values["expense"]
            print(f"{month}: income={income:.2f} expense={expense:.2f} profit={income - expense:.2f}")
    elif args.command == "export":
        rows = load_ledger(args.store)
        out = Path(args.out)
        out.parent.mkdir(parents=True, exist_ok=True)
        if not rows:
            print("No rows to export.")
            return
        headers = list(rows[0].keys())
        with out.open("w", encoding="utf-8") as f:
            f.write(",".join(headers) + "\n")
            for row in rows:
                f.write(",".join(str(row[h]) for h in headers) + "\n")
        print(f"Exported {len(rows)} rows to {out}")


if __name__ == "__main__":
    main()
