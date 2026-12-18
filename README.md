# Powers of trace distance separate complete and conditional contraction

**Authors:** Haobo Ma, Wenlin Zhang

We answer the faithful-divergence question of Hirche, George, Nuradha and Wilde (arXiv:2608.27171v1, Section 9, second bullet) by showing that powers of trace distance with exponent p>1 give complete coefficient lambda^p and conditional coefficient lambda for a noisy binary measurement of strength lambda. For every finite-dimensional channel, raising trace distance to such a power raises the complete coefficient to that power and leaves the conditional coefficient unchanged. Two additional classical reference flags give the conditional lower bound. At exponent two, the binary channel also has a sharp nonlinear bound for the conditional distance at every input value.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25385605](https://doi.org/10.5281/zenodo.25385605)
- Concept DOI: [https://doi.org/10.5281/zenodo.25385604](https://doi.org/10.5281/zenodo.25385604)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [hirche-george-nuradha-wilde-2026-faithful-conditional-gap](https://mathesis-omega-research.apps.chrono-ai.fun/papers/hirche-george-nuradha-wilde-2026-faithful-conditional-gap?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Powers of trace distance separate complete and conditional contraction. Mathesis, version 2. https://doi.org/10.5281/zenodo.25385605

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/34f87349e8da902d47b0dc3737cbcc10597b8831/D5/S3/Quantum/Divergence/FaithfulConditionalGap.lean#L469) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/34f87349e8da902d47b0dc3737cbcc10597b8831/D5/S3/Quantum/Divergence/FaithfulConditionalGap.lean#L469) | No public receipt |
| Proposition (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/34f87349e8da902d47b0dc3737cbcc10597b8831/D5/S3/Quantum/Divergence/FaithfulConditionalGap.lean#L469) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
