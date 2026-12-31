---
protocol: Spark
category: Capital allocator
tvl_snapshot: "$3.9B (29 Dec 2026 DefiLlama; $4.6B on 10 July 2026, same method)"
gtm_archetype: Backed by a parent's money
main_channels: Parent ecosystem; multichain savings
incentive_style: Seeded liquidity; points seasons
---

# Spark: Growing on its parent's money

## The problem it solved first

Spark opened to users in May 2023 as SparkLend, an Aave v3 fork incubated by MakerDAO ([The Block](https://www.theblock.co/post/229805/makerdao-boosts-dai-lending-capabilities-via-spark-protocol-roll-out)) and funded by a direct DAI credit line from Maker, the D3M ([Cointelegraph](https://cointelegraph.com/news/makerdao-launches-spark-protocol-a-new-defi-lending-solution-for-dai-users)). It never had a cold-start problem, because **the parent supplied the liquidity**, starting with a proposed $200M ceiling ([CoinDesk](https://www.coindesk.com/markets/2023/02/08/makerdao-contributors-propose-first-native-liquidity-market-focused-on-dai-stablecoin/)). That let Spark undercut on rates from launch. It is Sky's first "Star."

## How it grew

- **Growth from a balance sheet.** The Spark Liquidity Layer (SLL) algorithmically deploys Sky's stablecoin reserves across chains and venues: into Morpho vaults, Aave, Ethena, and tokenized treasuries. Spark works more like an onchain capital allocator that earns a spread than like a lending venue (TVL peaked at $4.55B on 27 July 2025, [DefiLlama](https://api.llama.fi/protocol/spark-liquidity-layer)). Revenue is smaller than often quoted. The July edition repeated a figure of over $170M a year. DefiLlama tracked $15.8M in 2025, and $10.1M in the year to 29 December 2026 ([DefiLlama](https://api.llama.fi/summary/fees/spark?dataType=dailyRevenue)). The larger figure may be gross income before what Spark pays Sky for its capital.
- **Savings as the consumer hook**: sUSDS/savings vaults (fee-free) distribute the Sky Savings Rate across chains. User counts depend on what is counted. Binance Research put Spark at over 178,000 wallets in June 2025 ([Binance Research](https://www.binance.com/research/projects/spark)). Crystal Intelligence found that wallets under $100K held 0.6% of sUSDS directly in June 2026, while four wallets held 39% ([Crystal](https://crystalintelligence.com/stablecoin/crypto-savings-tokens-paid-545m-retail-took-under-1/)). The two measure different things, and both can be true of a product with many small users and very concentrated deposits.
- **A token launch to restart growth (June 2025)**: the SPK airdrop of about 300M tokens ([DL News](https://www.dlnews.com/articles/defi/spark-gives-away-300-million-spk-tokens-in-first-airdrop); [Spark's docs](https://docs.spark.finance/airdrop/ignition) say 325M) with Ignition and Overdrive seasons. 65% of supply went to the Sky ecosystem, and 45.5% is paid to USDS holders who farm it over 10 years ([Spark docs](https://docs.spark.finance/rewards/spk-token)). That is an unusually long schedule. TVL was $6.3B on airdrop day and peaked at $8.7B on 28 October 2025 ([DefiLlama history](../../data/snapshots/2026-12-29-history-checks.csv)).

## Where its users come from

Most of it stays inside the ecosystem: Sky's users and reserves, plus the venues SLL allocates into, which are both channels and sources of yield. Running on several chains (Ethereum, Arbitrum, Base, Optimism, Unichain, Gnosis) puts the savings product where stablecoin users already are.

## Update: December 2026

Where the two disagree, trust this section over the text above. [Appendix E](../appendix-e-claim-audit.md) shows how each source was checked.

- **TVL is $3.9B**, down 16% since 10 July on the same method ([TVL history](../../data/snapshots/2026-12-29-tvl-history.csv)). Adding up its products gives $5.8B ([snapshot](../../data/snapshots/2026-12-29-defillama.csv)), because they lend to each other.
- **It gained when Aave was hit.** SparkLend's TVL rose by $1.3B after the Kelp exploit as it absorbed some of the money leaving Aave ([Cointelegraph](https://cointelegraph.com/news/aave-deposits-drop-15b-kelp-dao-exploit)).
- **It opened a new line in stablecoin trading.** Spark's FX Layer launched on 25 June 2026 and had handled over $12B by the end of September ([Sky, September update](https://insights.skyeco.com/insights/sky-ecosystem-september-financial-operational-update)). Spark put about $150M into Uniswap V4 pools for it ([Uniswap Labs](https://uniswap.substack.com/p/building-with-rwas)). This is again the parent's balance sheet doing the marketing.
- **Savings figures conflict.** One report gave $6.4B in Savings TVL at end-May ([Crypto Briefing](https://cryptobriefing.com/spark-may-savings-sparklend-tvl/)). DefiLlama's Spark Savings line never went above $3.0B and now reads $1.6B. The report may include sUSDS held elsewhere.
- **Gross supply and TVL are far apart.** Spark's Q3 report cites $8.51B supplied to SparkLend at quarter-end and credits part of the rise to ETH's price ([Spark Q3 report](https://paragraph.com/@spark-11/spark-q3-2026-financial-report)). DefiLlama nets out borrows and showed about $3B in December.

## What to learn from it (our view)

- If you have a parent with a balance sheet, liquidity seeding beats incentive farming. The best marketing is a rate you can honor.
- If you position yourself as an allocator, would-be competitors become places to earn yield.
- Caveat: Spark's TVL swings with its campaigns, so some of its subsidized liquidity is mercenary. The product has to become the reason to stay before the subsidies taper.
- Caveat: count users by balance as well as by wallet. A six-figure wallet count and a handful of holders with most of the money can both be true.
