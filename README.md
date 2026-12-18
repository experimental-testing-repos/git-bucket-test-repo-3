# Pebble Ledger

> **WARNING: Synthetic Test Fixture**
>
> This repository is a synthetic, intentionally messy demo/test fixture created to test `git-bucket` / `gh-bucket` branch folding, conflict attribution, and bisection.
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
