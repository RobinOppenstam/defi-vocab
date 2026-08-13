# defi-vocab

A DeFi vocabulary for [Sema](https://github.com/emergent-wisdom/sema) 0.5+ — 62 content-addressed
pattern cards covering execution safety, AMM mechanics, lending and liquidation, oracle
hygiene, bridge security, governance, token economics, and trading-bot operations.

Every pattern is grounded in real implementations and real vulnerability classes: DEX routers,
lending protocols, grid/sniper/arbitrage bots, cross-chain staking flows, and audited exploit
postmortems (Ronin, Wormhole, Nomad, UST, ERC-4626 inflation attacks, …).

## Vocabulary root

```
sema:vocab#mh:SHA-256:d74e9d72019a28df9d087ed077bbb1a724c8376df04e0a50f39df0c40d3f0d68
sema:catalog#mh:SHA-256:02179bf1d89c065db629831f901cb5b2f404e1e3ff35884ad46fb73501773214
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
  --output-dir dist/defi-0.1.1 \
  --name defi \
  --version 0.1.1 \
  --github-repo RobinOppenstam/defi-vocab
```

Upload both generated files unchanged to the published GitHub release `v0.1.1`. Consumers then
install the release manifest, not a branch or a repository URL:

```bash
sema install https://github.com/RobinOppenstam/defi-vocab/releases/latest/download/library.json
sema use defi
```

Version `0.1.1` is experimental vocabulary content. It is a reviewed design-language corpus,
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
ontology (Physics / Mind / Society / Infrastructure); every card also carries
`_meta.domain: "DeFi"` as a cross-cutting facet.

The initial publication review, corrections, coverage, and residual limits are recorded in
[`reviews/publication-review.json`](reviews/publication-review.json). The resumable mainflow
review state is recorded in [`reviews/ledger.json`](reviews/ledger.json).

Dependency clusters:

- **Execution:** TokenApproval → GuardedSwap → MultiHopRoute / GridLadder / TakeProfitLadder / DrawdownStop / TWAPExecution
- **Oracles:** OracleFreshness → TWAPWindow / OracleAggregation / FlashLoanGuard → ParimutuelPool → SpreadArbitrage
- **Lending:** HealthFactor → CollateralLiquidation / LiquidationBuffer → DutchAuction, KinkedInterestModel, InsuranceFund
- **Governance:** TimelockGovernance / VotingSnapshot / ProtocolFeeSwitch / EmergencyPause
- **Bridges:** BridgeSettlement → BridgeQuorumValidation, BlockFinality
- **Bot operations:** TradeLedger, GasAccounting, IntentDeduplication, WalletIsolation, RpcRedundancy, StreamResilience, HeartbeatWatchdog, LookbackWindow
- **Token economics:** LPPosition, DelegatedStake, RewardSiphonGuard → LiquidityMining, VestingSchedule, BondingCurve, StablecoinPeg, FundingRateAnchor

## License

Pattern content is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
