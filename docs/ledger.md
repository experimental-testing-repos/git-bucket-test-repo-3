# Pebble Ledger Guide

Pebble Ledger models an in-memory append-only ledger of monetary entries.

## Core Concepts

- **Entry**: Immutable record with `account`, `amount`, `currency`, and optional `memo`.
- **Ledger**: Holds entries, computes per-account balances, and supports transfers.
- **Rounding**: Uses deterministic `Decimal` half-up rounding to 2 decimal places.
- **Currency**: Supports `USD`, `EUR`, `GBP`, `JPY`, and `CAD` with case-insensitive normalization.
