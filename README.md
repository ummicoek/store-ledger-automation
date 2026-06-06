# store-ledger-automation

Practical open-source toolkit for recording, auditing, and automating small store income and expense data.

This project is designed for maintainers and small-business operators who want a simple, auditable, and automation-friendly ledger workflow rather than a heavyweight accounting system.

## Why this project exists

Small stores usually track income and expenses in spreadsheets, chat screenshots, or paper notes. That approach is fast to start, but painful to maintain:

- inconsistent categories
- missing audit trails
- manual monthly summaries
- poor backup hygiene
- hard to review changes over time

**store-ledger-automation** turns that into a structured workflow:

- record transactions through clean CLI commands
- keep the data in portable CSV / JSON
- generate profit/loss and category reports
- maintain audit-friendly history
- make the whole process easier to review, test, and automate

## Who this is for

This repository is aimed at:

- maintainers who want a simple financial workflow project they can actually evolve
- developers exploring small-business automation patterns
- contributors interested in data hygiene, reporting, and CLI tooling
- reviewers who want a compact but realistic example of maintainer workflows

## Core features

- multi-store ledger
- income and expense recording with categories
- daily / weekly / monthly summaries
- CSV import and export
- JSON backup and restore
- audit trail per transaction
- duplicate detection and validation helpers
- CLI-first workflow
- reporting for profit / loss, categories, and cashflow

## Example maintainer workflows

This repository is intentionally useful as a **maintainer workflow showcase**, not just an end-user app.

Typical maintainer tasks include:

- triaging issues by category: `bug`, `docs`, `feature`, `data-model`, `reporting`, `automation`
- reviewing pull requests that touch schema, validation, or report logic
- improving onboarding docs for new contributors
- adding small automation around reporting and release notes
- maintaining backwards compatibility for ledger formats

## Example Codex / automation usage

Codex is useful here because many changes are small, repetitive, and review-intensive:

- reviewing PRs for data-model consistency
- checking report accuracy assumptions
- summarizing issue threads
- suggesting validation rules
- drafting documentation improvements
- generating release summaries from PR titles and commit history

See [`docs/codex-workflows.md`](docs/codex-workflows.md) for examples.

## Data model

The ledger is intentionally simple:

- `date`
- `store`
- `type` (`income` / `expense`)
- `category`
- `amount`
- `currency`
- `note`
- `created_at`
- `source`
- `record_id`

That simplicity is deliberate. The goal is not to become a full ERP/accounting suite, but to remain a clean, maintainable foundation for small-store automation.

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
ledger add --store "Toko Amin" --type income --category sales --amount 125000 --note "Penjualan pagi"
ledger report monthly --store "Toko Amin"
ledger export csv --store "Toko Amin" --out reports/toko-amin.csv
```

## Repository structure

```
store-ledger-automation/
├── README.md
├── CONTRIBUTING.md
├── SECURITY.md
├── LICENSE
├── docs/
│   ├── overview.md
│   ├── codex-workflows.md
│   └── security-audit.md
├── src/
│   └── store_ledger/
│       ├── cli.py
│       ├── ledger.py
│       ├── reports.py
│       ├── io_utils.py
│       └── audit.py
├── tests/
└── sample-data/
```

## Contributing

Contributions are welcome, especially around:

- better validation rules
- import/export formats
- reporting views
- documentation clarity
- automation examples
- test coverage

Please read [`CONTRIBUTING.md`](CONTRIBUTING.md) before opening large changes.

## Security

Even for small ledger tools, data correctness matters.

If you find a data-loss issue, export bug, audit-trail inconsistency, or validation bypass, please follow the guidance in [`SECURITY.md`](SECURITY.md).

## License

MIT
