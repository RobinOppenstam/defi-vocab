# Reviewing a DeFi pattern card

This is the judgment layer for the DeFi vocabulary. Schema validation and hashes prove structural consistency; they do not prove that a card is useful, correctly scoped, or true.

## Review one card at a time

1. Read the governing principles and the card's complete section in the generated design manual.
2. State the consuming scenario: what does an agent do differently after resolving this card?
3. Follow that behavior to a concrete failure before matching it against a checklist.
4. Compare the card in both directions with its sidecar: mechanism, invariants, preconditions, postconditions, failure modes, removability, layer rationale, broad-use intersection, `varies`, extensions, tensions, and family boundary.
5. Check direct and transitive consumers when the card has fan-in. A reusable ancestor must admit every legitimate context of its dependents.
6. Classify each concern by placement: parent identity, quantitative parameter, specialized descendant, caller policy, or reviewer diagnostic.
7. Record the verdict and reasoning in `reviews/ledger.json`, including `SOUND` results and rejected alternatives.
8. After consequential edits, obtain an independent review that measures and reasons from the sources rather than accepting the first verdict. A personal-repository owner may explicitly waive this gate, but the ledger must record the waiver rather than mislabel it as independent approval.
9. Measure the combined cascade and apply all accepted hashed edits once.

## Ordered semantic checks

- **Usefulness:** would resolving the card force a competent agent to consider something it would otherwise skip?
- **Identity:** if an implementation omits a proposed contract, does it stop being this pattern in every broad-use context?
- **Truth:** can the invariant actually hold, including boundary states, recovery actions, price movement, time, rounding, and adversarial scheduling?
- **Internal consistency:** does any invariant contradict the mechanism, pre/postconditions, failure modes, parameters, or the sidecar's declared variance?
- **Family boundary:** does the mechanism perform a sibling's defining operation, or duplicate a concept that should instead be referenced or specialized?
- **Layer:** what does the mechanism structurally require to execute—substrate reality, authored machinery, single-party judgment, or independent parties?
- **Testability:** can independent agents determine compliance without importing an unstated deployment policy or external quality threshold?
- **Payload discipline:** does the card state the contract while the sidecar carries the reason? Explanations containing “because” usually belong in commentary.

## Recurring DeFi defect classes

- An invariant forbids the recovery action needed when the system is already unsafe.
- An admission check is stated as a permanent guarantee despite later price, liquidity, or correlation movement.
- Per-child limits can be laundered by splitting one parent action against the same state.
- A ledger promises current valuation without naming the external mark snapshot.
- A time average is treated as requiring full-window control rather than magnitude times duration.
- An oracle median is described as immovable without a majority rather than bounded by honest order statistics.
- Full-range AMM shares and concentrated-liquidity positions are conflated.
- A chain-specific settlement rule is reduced to one universal confirmation count.
- A protocol card embeds caller risk policy that legitimately varies across deployments.
- A security control is placed in Physics even though it is authored infrastructure.

## Evidence and negative results

Empty fields are not defects by themselves, field count is not quality, and automated similarity or lint scores do not decide whether a concept deserves a card. Tools may nominate a card or prove a mechanical contradiction; they do not replace the consuming scenario, broad-use test, or recorded judgment.

The ledger is the resumable state of the review. If a handle has no current ledger entry, treat it as unread.
