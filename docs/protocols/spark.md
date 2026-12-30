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

Spark opened to users in May 2023 as SparkLend, an Aave v3 fork incubated by MakerDAO ([The Block](https://www.theblock.co/post/229805/makerdao-boosts-dai-lending-capabilities-via-spark-protocol-roll-out)) and funded by a direct DAI credit line from Maker, the D3M ([Cointelegraph](https://cointelegraph.com/news/makerdao-launches-spark-protocol-a-new-defi-lending-solution-for-dai-users)). It never had a cold-start problem. **The parent supplied the liquidity**, starting with a proposed $200M ceiling ([CoinDesk](https://www.coindesk.com/markets/2023/02/08/makerdao-contributors-propose-first-native-liquidity-market-focused-on-dai-stablecoin/)), letting Spark undercut on rates from launch. It is Sky's first "Star."

## GTM & growth levers

- **Balance-sheet GTM.** The Spark Liquidity Layer (SLL) algorithmically deploys Sky's stablecoin reserves across chains and venues: into Morpho vaults, Aave, Ethena, and tokenized treasuries. Spark is less a lending venue than an onchain capital allocator earning spread at scale (TVL peaked at $4.55B on 27 July 2025, [DefiLlama](https://api.llama.fi/protocol/spark-liquidity-layer)). Revenue is smaller than often quoted. The July edition repeated a figure of over $170M a year. DefiLlama tracked $15.8M in 2025, and $10.1M in the year to 29 December 2026 ([DefiLlama](https://api.llama.fi/summary/fees/spark?dataType=dailyRevenue)). The larger figure may be gross income before what Spark pays Sky for its capital.
- **Savings as the consumer hook**: sUSDS/savings vaults (fee-free) distribute the Sky Savings Rate across chains. User counts depend on what is counted. Binance Research put Spark at over 178,000 wallets in June 2025 ([Binance Research](https://www.binance.com/research/projects/spark)). Crystal Intelligence found that wallets under $100K held 0.6% of sUSDS directly in June 2026, while four wallets held 39% ([Crystal](https://crystalintelligence.com/stablecoin/crypto-savings-tokens-paid-545m-retail-took-under-1/)). The two measure different things, but both fit a product with many small users and very concentrated deposits.
- **Token launch as re-acceleration (June 2025)**: the SPK airdrop of about 300M tokens ([DL News](https://www.dlnews.com/articles/defi/spark-gives-away-300-million-spk-tokens-in-first-airdrop); [Spark's docs](https://docs.spark.finance/airdrop/ignition) say 325M) with Ignition and Overdrive seasons. 65% of supply went to the Sky ecosystem, and 45.5% is paid to USDS holders who farm it over 10 years ([Spark docs](https://docs.spark.finance/rewards/spk-token)), an unusually long-duration design. TVL was $6.3B on airdrop day and peaked at $8.7B on 28 October 2025 ([DefiLlama history](../../data/snapshots/2026-12-29-history-checks.csv)).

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
- Caveat: count users by balance, not by wallet. A six-figure wallet count and a handful of holders with most of the money can both be true.
