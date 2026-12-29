---
protocol: Spark
category: Capital allocator
tvl_snapshot: "$3.9B (29 Dec 2026 DefiLlama; $4.6B on 10 July 2026, same method)"
gtm_archetype: Capital seeding
main_channels: Parent ecosystem; multichain savings
incentive_style: Seeded liquidity; points seasons
---

# Spark: Capital as Go-To-Market

## Founding wedge

Spark launched in 2023 as SparkLend, an Aave-v3-fork money market incubated by MakerDAO and seeded directly from Maker's balance sheet via the D3M credit line. It never had a cold-start problem. **The parent supplied billions in day-one liquidity**, letting Spark undercut on rates from launch. It is Sky's first "Star."

## GTM & growth levers

- **Balance-sheet GTM.** The Spark Liquidity Layer (SLL) algorithmically deploys Sky's stablecoin reserves across chains and venues: into Morpho vaults, Aave, Ethena, and tokenized treasuries. Spark is less a lending venue than an onchain capital allocator earning spread at scale (reported peak deployment near $2.8B; >$170M annualized revenue at peak; time-sensitive, reported: PANews research, not primary Spark disclosures).
- **Savings as the consumer hook**: sUSDS/savings vaults (fee-free) distribute the Sky Savings Rate across chains. User figures are largely unverifiable: ~200K users and $2.45B+ AUM circulate in secondary coverage, but onchain analysis found only ~2,800 identifiable retail wallets, with sUSDS supply concentrated among a handful of institutional holders. Treat the retail-adoption story with caution.
- **Token launch as re-acceleration (June 2025)**: the SPK airdrop (300M tokens) with Ignition/Overdrive points seasons rewarding deposits, borrowing, and referrals. 65% of supply flows to users over 10 years, an unusually long-duration design. TVL peaked around $8.2–8.6B around the campaign (sources vary) and sits at $6.3B at snapshot.

## Distribution channels

Primarily intra-ecosystem: Sky's user base and reserves, plus the venues SLL allocates into (which are both channels and yield sources). Multichain deployment (Ethereum, Arbitrum, Base, Optimism, Unichain, Gnosis) distributes the savings product where stablecoin users already sit.

## Update: December 2026

Where this section and the text above disagree, this section is newer. How each source was checked: [Appendix E](../appendix-e-claim-audit.md).

- **TVL is $3.9B**, down 16% since 10 July on the same method ([TVL history](../../data/snapshots/2026-12-29-tvl-history.csv)). Adding up its products gives $5.8B ([snapshot](../../data/snapshots/2026-12-29-defillama.csv)), because they lend to each other.
- **It gained when Aave was hit.** SparkLend's TVL rose by $1.3B after the Kelp exploit as it absorbed some of the money leaving Aave ([Cointelegraph](https://cointelegraph.com/news/aave-deposits-drop-15b-kelp-dao-exploit)).
- **Savings figures conflict.** One report gave $6.4B in Savings TVL at end-May ([Crypto Briefing](https://cryptobriefing.com/spark-may-savings-sparklend-tvl/), read only as a search extract). DefiLlama's Spark Savings line never went above $3.0B and now reads $1.6B. The report may include sUSDS held elsewhere.
- **Gross supply and TVL are far apart.** Spark's Q3 report cites $8.51B supplied to SparkLend at quarter-end and credits part of the rise to ETH's price ([Spark Q3 report](https://paragraph.com/@spark-11/spark-q3-2026-financial-report)). DefiLlama nets out borrows and showed about $3B in December.

## GTM lessons (inference)

- If you have a parent with a balance sheet, liquidity seeding beats incentive farming. Rates you can honor are the best marketing.
- Allocator positioning converts would-be competitors into yield sources.
- Caveat: Spark's TVL swings around campaign cycles show subsidized liquidity is mercenary at the margin. The moat must migrate from rates to product before subsidies taper.
- Caveat: a widely repeated "200K retail users" figure does not survive onchain scrutiny. Check the user-adoption story yourself rather than citing secondary coverage, especially for a protocol whose growth is otherwise parent-seeded.
