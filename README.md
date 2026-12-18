# Pebble Ledger

> **Experimental Testing Repository — Not for Production Use**
>
> - **Purpose:** Built strictly for testing open-source developer tools against realistic, messy live Git/GitHub data. Use at your own risk.
> - **100% Fictional:** All names, modules, data, and scenarios in this repository are fictional. Any resemblance to real persons, companies, or projects is purely coincidental.
> - **AI-Generated:** This repository (including its git history, code, and pull requests) was generated with AI assistance with intentionally varying levels of complexity and slop.
> - **Community Welcome:** Others are welcome to use this repository for testing or open issues/PRs suggesting improvements to the test cases.
> - **License:** Dual-licensed under **MIT OR Apache-2.0** at your option.

> **WARNING: Synthetic Test Fixture**
>
> This repository is a synthetic, intentionally messy testing/test fixture created to test `git-bucket` / `gh-bucket` branch folding, conflict attribution, and bisection.
> It is **NOT** for real production use.
>
> Dual-licensed under **MIT OR Apache-2.0**.

Pebble Ledger is a fictional, zero-dependency Python ledger library using only the Python standard library.

## Quick Start

```python
from pebble import Ledger

ledger = Ledger()
ledger.record("checking", "100.00", memo="opening balance")
ledger.transfer("checking", "savings", "25.00", memo="rainy day")
print(ledger.balance("checking"))
```

## Running Tests

```bash
python3 -m unittest discover -s tests
```
