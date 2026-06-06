# Contributing

Thanks for your interest in improving `store-ledger-automation`.

This project is designed to be a practical, contributor-friendly open-source toolkit for recording, auditing, and automating small store income and expense data.

## How to contribute

### 1. Open an issue first for large changes
If the change touches:
- data model
- export / import format
- audit trail behavior
- CLI structure
- reporting logic

please open an issue first so we can discuss scope.

### 2. Keep changes focused
Small, reviewable pull requests are preferred.

Good examples:
- fix a validation bug
- improve a report format
- clarify documentation
- add a missing test
- improve error messages

### 3. Use clear PR descriptions
A good PR description should explain:
- what changed
- why it changed
- what was tested
- whether it affects existing ledger data formats

### 4. Be careful with data compatibility
This project values:
- data correctness
- auditability
- predictable imports / exports
- backwards compatibility where reasonable

If your change could alter stored data behavior, please call that out explicitly.

## Development setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
```

## Running checks

```bash
pytest
```

## Code style
- keep functions small and readable
- prefer explicit names over clever names
- keep CLI behavior predictable
- keep report output formats stable

## Code of conduct
Be respectful, practical, and constructive.
