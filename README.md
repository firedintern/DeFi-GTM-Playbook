# DeFi GTM Playbook

**How the leading DeFi protocols went to market and grew**: fifteen protocol case studies, a cross-protocol synthesis, and a condensed playbook for builders. Edition v14, December 2026.

This project looks at how the most successful DeFi protocols went to market and grew, and turns the patterns into a playbook you can repeat. It is open source. Corrections, updates as protocols evolve, and new case studies are welcome via PR (see [CONTRIBUTING.md](CONTRIBUTING.md)).

**[Download the full playbook as a PDF](https://firedintern.github.io/DeFi-GTM-Playbook/DeFi-GTM-Playbook.pdf)**: every case study, the synthesis, the condensed playbook and the glossary in one file, rebuilt whenever the docs change.

**Try the interactive tools** built on this research at [firedintern.github.io/DeFi-GTM-Playbook](https://firedintern.github.io/DeFi-GTM-Playbook/):

- **[Find your growth model](https://firedintern.github.io/DeFi-GTM-Playbook/)**: answer 10 questions and get the closest growth model from the case studies, the trap that comes with it, your stage-appropriate playbook steps, and a live DeFiLlama benchmark showing where that pattern sits today. If you don't have an idea yet, it recommends a starting point instead of a diagnosis. The [matching spec](site/matching-logic.md) shows exactly how it scores.
- **[Compare growth models](https://firedintern.github.io/DeFi-GTM-Playbook/compare.html)**: put any two growth models side by side (what each launched with, where users come from, how it rewards them, the trap each carries). It helps most with pairs that look alike, like Aave vs. Morpho or Maple vs. Ondo.
- **[Will your incentives last?](https://firedintern.github.io/DeFi-GTM-Playbook/calculator.html)**: check whether an incentive plan would start a loop that survives after rewards stop or just rent mercenary TVL, and get the one fix that would help most.

All three are static, self-contained pages (no tracking, no external calls beyond the optional live DeFiLlama lookup) that read directly from the case studies below.

## What's new in v14 (December 2026)

- **New case study: [Hyperliquid](docs/protocols/hyperliquid.md)**, the first perpetuals exchange in the set.
- **Every case study has a December 2026 update** with claims linked to their sources.
- **[Claim audit](docs/appendix-e-claim-audit.md)**: what the July edition got wrong, what is still open, and how each claim was checked.
- **[Onchain proof](docs/appendix-d-onchain-proof.md)**: claims you can re-check against Ethereum with one command.
- **[Raw data](data/snapshots/)**: the dataset behind the TVL table.

**Want to help?** Most data claims now link to a source, and the [claim audit](docs/appendix-e-claim-audit.md#older-claims-checked-in-the-final-review) lists what is still open. Pick a question or any claim without a link, find a source, and [confirm or correct the claim](CONTRIBUTING.md#verify-a-claim).

## Contents

- **[Market snapshot](docs/01-market-snapshot.md)**: the fifteen-protocol set, TVL, and the main way each one grows.
- **Case studies** (in `docs/protocols/`): [Aave](docs/protocols/aave.md), [Lido](docs/protocols/lido.md), [Morpho](docs/protocols/morpho.md), [Sky (MakerDAO)](docs/protocols/sky-maker.md), [Spark](docs/protocols/spark.md), [EigenCloud](docs/protocols/eigencloud.md), [Ethena](docs/protocols/ethena.md), [Maple Finance](docs/protocols/maple-finance.md), [JustLend](docs/protocols/justlend.md), [Ondo Finance](docs/protocols/ondo-finance.md), [ether.fi](docs/protocols/etherfi.md), [Uniswap](docs/protocols/uniswap.md), [Curve](docs/protocols/curve.md), [Pendle](docs/protocols/pendle.md), [Hyperliquid](docs/protocols/hyperliquid.md).
- **[What the protocols have in common](docs/15-synthesis.md)**: the recurring patterns, a test for incentive quality, how each protocol grew side by side, and common mistakes.
- **[The short version](docs/16-playbook.md)**: the steps for a new DeFi protocol's GTM, in order.
- **[Builder's guide](docs/17-builders-guide.md)**: maps common builder situations ("designing a points campaign," "getting built into a bigger app") to the case studies worth reading.
- **[Appendix A: how we chose the protocols](docs/appendix-a-methodology.md)**: protocol selection rationale and the order of sources we trust.
- **[Appendix B: key terms](docs/appendix-b-glossary.md)**: the mechanics behind the growth loops (LP tokens, looping, LSTs/LRTs, points, veTokenomics, and more), each explained by why it matters for GTM, plus how to read TVL, fees and revenue. Skim this first if you're new to DeFi.
- **[Appendix C: the risk ladder](docs/appendix-c-risk-ladder.md)**: why APY alone is not a GTM metric, an eight-rung risk taxonomy (adapted from Re7 Capital) from native staking to basis trading, and which case studies sit on which rung.
- **[Appendix D: onchain proof](docs/appendix-d-onchain-proof.md)**: contract reads that back specific claims, and a script to repeat them.
- **[Appendix E: claim audit](docs/appendix-e-claim-audit.md)**: corrections, confirmations and open questions.

## How we work and how to read the claims

The protocol set is fixed: Aave, Lido, Morpho, Sky (MakerDAO), Spark, EigenCloud (EigenLayer), Ethena, Maple Finance, JustLend, Ondo Finance, ether.fi, Uniswap, Curve, Pendle, and Hyperliquid, anchored on the DeFiLlama TVL leaderboard and finalized editorially (see [Appendix A](docs/appendix-a-methodology.md)). Each profile covers the problem it solved first, how it launched and grew, where its users come from, and where it stands now.

Three types of statement appear in this document, and they carry different confidence:

1. **Verified facts**: events described as corroborated by primary protocol announcements or multiple independent reports (launches, fundraises, partnerships). Stated plainly, with the source named for the important ones. Older data claims were re-checked in December 2026 and linked, corrected or removed; for what is still open see the [claim audit](docs/appendix-e-claim-audit.md).
2. **Time-sensitive metrics**: TVL, supply, revenue, user counts. Accurate at the stated snapshot (29 December 2026 in the market table and updates, July 2026 in older text) or at the cited report date, and will drift. Treat all figures as point-in-time.
3. **Analytical inference**: interpretation of why a tactic worked. These sit in the "What to learn from it (our view)" sections and in the synthesis, and should be read as argued judgment, not fact. Figures that could only be sourced to secondary summaries are marked "reported."

DeFi GTM rarely looks like SaaS GTM. There is usually no sales team at launch. Protocols grow through token incentives, liquidity bootstrapping, integrations, narrative and category creation, and increasingly by being embedded in exchanges, wallets, and fintech apps. In this playbook, **DeFi GTM is the system a protocol uses to acquire three scarce resources at the same time: users, liquidity, and credibility.**

### What we don't cover

This report is TVL-anchored, so three categories fall outside the case-study set: perpetual DEXs other than Hyperliquid (GMX, dYdX), cross-chain routers and aggregators (1inch, LiFi), and most Solana-native apps (Jupiter, Kamino). They follow related GTM patterns (trader flywheels, execution-quality selling, chain-native UX plus ecosystem incentives) and are sketched in the [synthesis](docs/15-synthesis.md#approaches-we-dont-fully-cover), but they are not covered in depth here. Metrics are point-in-time snapshots and the analysis reflects the market as of December 2026; re-verify figures before external use.

## License

Content is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) unless noted otherwise. Attribution appreciated; corrections and PRs welcome.
