# defi-vocab

A DeFi vocabulary for [Sema](https://github.com/emergent-wisdom/sema) 0.5+ — 80 content-addressed
pattern cards covering execution safety, AMM mechanics, lending and liquidation, oracle
hygiene, bridge security, governance, token economics, trading-bot operations, and
snapshot-bound trade decisions.

Every pattern is grounded in real implementations and real vulnerability classes: DEX routers,
lending protocols, grid/sniper/arbitrage bots, cross-chain staking flows, and audited exploit
postmortems (Ronin, Wormhole, Nomad, UST, ERC-4626 inflation attacks, …).

## Vocabulary root

```
sema:vocab#mh:SHA-256:c9c11ce89ef4b364dfa57077e5947c82cf20b78cda1b6e265f87395368b52546
sema:catalog#mh:SHA-256:1bc310f5e878ce0aa815db9b5f80509901d5b7df9d42ee6698afc71869353d3c
```

The semantic root fingerprints the definitions and dependency graph. The catalog root also
commits to catalog metadata such as taxonomy placement. Rebuilding from this repo reproduces
both roots byte-for-byte.

## Build it

```bash
pip install "semahash>=0.5,<0.6"
sema build defi.db --preset empty
SEMA_DB_PATH="$PWD/defi.db" sema apply --check --add patterns/
SEMA_DB_PATH="$PWD/defi.db" sema apply --add patterns/
SEMA_DB_PATH="$PWD/defi.db" sema root
```

`sema apply` refreshes derived identities and exact dependency pins in the source files.

## Package and publish

Sema 0.5 publishes vocabularies as a strict `library.json` manifest plus a deterministic
pattern ZIP. The package command re-reads the archive, verifies every identity and dependency,
recomputes both roots, and compiles a fresh SQLite read model before it succeeds.

```bash
sema package defi.db \
  --output-dir dist/defi-0.2.0 \
  --name defi \
  --version 0.2.0 \
  --github-repo RobinOppenstam/defi-vocab
```

Upload both generated files unchanged to the published GitHub release `v0.2.0`. Consumers then
install the release manifest, not a branch or a repository URL:

```bash
sema install https://github.com/RobinOppenstam/defi-vocab/releases/latest/download/library.json
sema use defi
```

Version `0.2.0` is experimental vocabulary content. It is a reviewed design-language corpus,
not a smart-contract audit or a guarantee that an implementation is safe.

## Author and review patterns

This repository follows Sema's main pattern-authoring flow. Start with the generated
[vocabulary design manual](docs/manuals/vocabulary-design.md), then use the
[review method](docs/guides/review-method.md) to record a scenario-first verdict for every
card in `reviews/ledger.json`. Proposed hashed changes live in `staging/` until consequential
fixes have independent approval or an explicit repository-owner release waiver.

```bash
python scripts/validate_review.py
python scripts/generate_design_manual.py
python scripts/audit/fan_in.py cascade <Handle>...
python scripts/validate_review.py --require-reviewed  # release gate
```

After the release gate passes, apply the whole reviewed batch once with Sema 0.5 against a
clean database. This avoids repeatedly rehashing dependent patterns and ensures derived IDs
and dependency pins are written by Sema rather than edited by hand. See `AGENTS.md` for the
complete repository workflow.

## Use it with an agent

```bash
claude mcp add sema -- uvx --from "semahash[mcp]" sema mcp
```

Then ask the agent to `sema_search` for concepts like *slippage*, *liquidation*, or
*reentrancy* — or handshake on any pattern reference to verify shared definitions.

## Structure

Patterns live in `patterns/*.json`, one card per file, with resolved dependency hashes so
each file is independently verifiable. The taxonomy places each pattern in Sema's shared
ontology (Physics / Mind / Society / Infrastructure). DeFi-authored cards carry
`_meta.domain: "DeFi"`; canonical bootstrap imports preserve their exact upstream identity
and metadata.

The initial publication review, corrections, coverage, and residual limits are recorded in
[`reviews/publication-review.json`](reviews/publication-review.json). The resumable mainflow
review state is recorded in [`reviews/ledger.json`](reviews/ledger.json).
The exact Sema 0.5.0 imports and their upstream commit are recorded in
[`reviews/bootstrap-import-0.5.0.json`](reviews/bootstrap-import-0.5.0.json), and the
release evidence is recorded in [`reviews/release-0.2.0.json`](reviews/release-0.2.0.json).

Dependency clusters:

- **Decision:** Option / Select → Decision → Gate → TradeDecision → guarded execution
- **Execution:** Lock → ReentrancyLock; StateAudit → GuardedSwap → MultiHopRoute / GridLadder / TakeProfitLadder / DrawdownStop / TWAPExecution
- **Oracles:** ExchangeRate → OracleFreshness → TWAPWindow / OracleAggregation / FlashLoanGuard → ParimutuelPool → SpreadArbitrage
- **Lending:** HealthFactor → CollateralLiquidation / LiquidationBuffer → DutchAuction, KinkedInterestModel, InsuranceFund
- **Governance:** TimelockGovernance / VotingSnapshot / ProtocolFeeSwitch / EmergencyPause
- **Bridges:** StateTransition → BridgeSettlement → BridgeQuorumValidation, BlockFinality
- **Bot operations:** CircuitBreaker → RpcRedundancy; Backoff → StreamResilience; TradeLedger, GasAccounting, IntentDeduplication, WalletIsolation, HeartbeatWatchdog, LookbackWindow
- **Token economics:** LPPosition, DelegatedStake, RewardSiphonGuard → LiquidityMining, VestingSchedule, BondingCurve, StablecoinPeg, FundingRateAnchor

## License

Pattern content is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
