# Appendix A: Protocol Selection Methodology

The protocol set was anchored on the DeFiLlama TVL leaderboard (July 2026) and finalized editorially by the research owner. We left out entries that teach little about GTM: Binance staked ETH (a centralized exchange product whose growth derives from Binance's user base, with no independent go-to-market), Securitize (a regulated TradFi tokenization firm whose growth motion is conventional enterprise sales, outside this report's DeFi-native scope), and similar issuers (Circle, Tether Gold).

We added others for coverage and contrast: Uniswap and ether.fi (rich, well-documented growth histories), Maple Finance and JustLend (respectively the clearest institution-first credit GTM and the clearest case of ecosystem-sponsored default status), Curve (added at the research owner's request: one of the oldest protocols in DeFi, well below the current top 10 by TVL, but the originator of incentive-market GTM, the ve model, and the Curve Wars / CVX meta-layer that no other case study covers), and Pendle (added at the research owner's request: the meta-yield venue that monetized the entire points era, the leverage layer under the Ethena, ether.fi, and EigenLayer campaigns, and the live case of the ve model's retirement via sPENDLE). Hyperliquid was added in December 2026 at the research owner's request, as the first perpetuals exchange in the set. The fifteen protocols therefore do not follow TVL rank strictly, but they cover every major GTM archetype: liquidity-first, embedded B2B, monetary distribution, capital seeding, category creation, points meta, compliance-first, sponsorship, developer-platform, incentive-marketplace, and meta-yield motions.

Two more exclusions make sense on current TVL but are debatable given their place in GTM history. **Compound** started COMP liquidity mining and is effectively the ancestor of everything in this report's Era 1. **Rocket Pool** put decentralization first in liquid staking, a real alternative to Lido's liquidity-first approach. Securitize is contrasted with Ondo in the [synthesis](15-synthesis.md#archetypes-not-fully-covered-here) rather than profiled.

For terms like "looping" or "veTokenomics," see [Appendix B: GTM grammar](appendix-b-glossary.md).

## Key sources

Sources sit next to the claims they support, in each case study. This page used to list outlets by name only, which nobody could check, so the list was replaced in December 2026.

**Order of preference**

1. **Onchain reads.** Contract values at a stated block ([Appendix D](appendix-d-onchain-proof.md)).
2. **DefiLlama.** TVL, fees, revenue, stablecoin supply and hacks, through the [free API](https://api-docs.defillama.com/). Saved copies are in [data/snapshots](../data/snapshots/).
3. **The protocol itself.** Governance votes, docs, reports and blog posts. Good for what was decided and when, weaker for how well it went.
4. **Named news outlets.** The Block, Cointelegraph, Fortune and others.
5. **Explainers and exchange blogs.** Background only.

**Saved data**

- [TVL history](../data/snapshots/2026-12-29-tvl-history.csv): each protocol on 10 July and 29 December 2026, and its peak.
- [Products](../data/snapshots/2026-12-29-defillama.csv): TVL, fees and revenue by product.
- [History checks](../data/snapshots/2026-12-29-history-checks.csv): the past values used to test older claims, each with the API address it came from.

**Where the evidence is thinnest**

- [JustLend](protocols/justlend.md): mostly first-party material.
- [Spark](protocols/spark.md): user counts and revenue differ widely between sources.
- [Ondo](protocols/ondo-finance.md): DefiLlama returns no TVL for it, so its size rests on one onchain count.

[Appendix E](appendix-e-claim-audit.md) records what was corrected and how each source was checked. This is research for strategy purposes, not investment advice.
