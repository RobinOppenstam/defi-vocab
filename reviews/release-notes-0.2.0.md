## DeFi vocabulary v0.2.0

This release adds canonical Sema 0.5.0 foundations and a DeFi-specific decision boundary, expanding the reviewed vocabulary from 62 to 80 patterns.

### Changes

- imports 17 exact bootstrap cards with full transitive closure and recorded upstream provenance
- specializes `ReentrancyLock` from `Lock`
- connects bridge lifecycle to `StateTransition`, swap verification to `StateAudit`, oracle prices to `ExchangeRate`, RPC recovery to `CircuitBreaker`, and stream reconnects to `Backoff`
- imports the minimal `Option` / `Select` / `Decision` / `Gate` decision core
- adds `TradeDecision#f895`, which commits one snapshot-bound trade or explicit no-trade after oracle, sizing, exposure, and slippage controls
- refreshes the 16 affected existing pattern IDs and dependency pins through one Sema 0.5 apply

### Verified roots

- semantic: `c9c11ce89ef4b364dfa57077e5947c82cf20b78cda1b6e265f87395368b52546`
- catalog: `1bc310f5e878ce0aa815db9b5f80509901d5b7df9d42ee6698afc71869353d3c`

### Artifact integrity

- `defi-patterns-0.2.0.zip`: `bc1670b282802704d1010621a937a7220b31e4ade787f5ef59b1e8321f175e70`
- `library.json`: `0e473b0264a5a62ab2649aa3e9dcece8de463ae8ea9748923e8ef705d372d854`

The exact release package was rebuilt independently and passed an isolated `sema update defi` test from v0.1.1.

This remains experimental vocabulary content, not a smart-contract audit or a guarantee that an implementation is safe.
