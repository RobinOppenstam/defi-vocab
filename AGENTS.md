# DeFi vocabulary authoring

Read these before changing a pattern:

1. `docs/manuals/vocabulary-design.md`, beginning with **Governing principles** and then the section for the pattern under review.
2. `docs/guides/review-method.md`.
3. The pattern's existing record in `reviews/ledger.json`.

The manual is a deliberation instrument. Review one card at a time and ask what a consuming agent will do with it and where that behavior can go wrong before consulting the defect checklist. Do not infer that an unmentioned card is sound; every verdict, including `SOUND`, needs a reason in the ledger.

The card is runtime payload; the sidecar is review evidence. Put the enforceable claim in `patterns/<Handle>.json` and its justification, alternatives, tensions, and rejected fixes in `data/design_critique.json`. A requirement belongs in a reusable card only when omitting it would cease to be that pattern across every declared broad-use context.

Measure fan-in before editing hashed fields:

```bash
python scripts/audit/fan_in.py pattern <Handle>
python scripts/audit/fan_in.py cascade <Handle>...
```

Reason read-only across the intended batch, stage all accepted card changes, then apply once to a clean project database. Never hand-edit derived identities or cascade pins. Use Sema 0.5's `sema apply` workflow to mint and rewrite them in topological order.

After changing patterns or commentary:

```bash
python scripts/validate_review.py
python scripts/generate_design_manual.py
git diff --check
```

For a release, rebuild from an empty database, package with `sema package`, verify the generated manifest and ZIP, and test `sema update defi` from the previous public version. Published versions are immutable; changes always receive a new version.
