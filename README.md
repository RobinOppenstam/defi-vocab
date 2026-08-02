# defi-vocab

A DeFi vocabulary for [Sema](https://github.com/emergent-wisdom/sema) — 62 content-addressed
pattern cards covering execution safety, AMM mechanics, lending and liquidation, oracle
hygiene, bridge security, governance, token economics, and trading-bot operations.

Every pattern is grounded in real implementations and real vulnerability classes: DEX routers,
lending protocols, grid/sniper/arbitrage bots, cross-chain staking flows, and audited exploit
postmortems (Ronin, Wormhole, Nomad, UST, ERC-4626 inflation attacks, …).

## Vocabulary root

```
sema:vocab#mh:SHA-256:e656eaaff8dcac37...
```

The root is the Merkle fingerprint of the entire vocabulary. Rebuilding from this repo
reproduces it byte-for-byte — if your root matches, you have exactly this library.

## Build it

```bash
pip install semahash            # or: uvx --from "semahash[mcp]" ...
sema build defi.db --preset empty
sema use defi.db
sema apply --add patterns/
sema root                       # compare against the root above
```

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
