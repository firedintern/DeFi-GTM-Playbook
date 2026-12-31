---
protocol: Sky (MakerDAO)
category: Stablecoin (CDP)
tvl_snapshot: "$4.6B (29 Dec 2026 DefiLlama; $6.1B on 10 July 2026, same method)"
gtm_archetype: Become the default dollar
main_channels: Collateral status; Stars; savings rates
incentive_style: Revenue-funded yield (DSR)
---

# Sky (MakerDAO): The upside and risk of being the default

## The problem it solved first

MakerDAO launched DAI in 2017, the first decentralized, overcollateralized stablecoin. It grew through **composability**: DAI became the default unit of account in early DeFi, the asset in Curve's 3pool and collateral everywhere. Maker never ran liquidity mining in its formative years. Demand came from DAI's usefulness and from the leverage CDPs made possible.

## How it grew

- **Growth came from where the money sits.** Sky competes by shaping where its stablecoins are held, borrowed, and reused. The Dai Savings Rate, the way it deploys reserves, and ecosystem seeding all move circulation directly. The clearest example is the Enhanced DSR at up to 8% ([approved 27 July 2023](https://cointelegraph.com/news/makerdao-increases-dai-yield-boost-demand)). DAI supply rose 25% in August, from $4.17B to $5.22B ([DefiLlama history](../../data/snapshots/2026-12-29-history-checks.csv)), though critics said much of it was large accounts borrowing DAI to earn the spread ([DL News](https://dlnews.com/articles/defi/high-yields-split-makerdao-community-as-dai-supply-surges/)).
- **Early into real-world assets.** Maker started moving reserves into Treasuries and corporate bonds in October 2022, with a first $500M ([The Block](https://www.theblock.co/post/175311/makerdao-initiates-500-million-investment-in-us-treasuries-corporate-bonds)). Monthly revenue went from $0.9M that month to $11.4M in December 2023 ([DefiLlama history](../../data/snapshots/2026-12-29-history-checks.csv)). High rates were now paying for growth, and incentives backed by revenue outlast those backed by emissions.
- **Endgame restructuring**: the August 2024 rebrand to Sky introduced USDS and SKY (1 MKR = 24,000 SKY, [The Block](https://www.theblock.co/post/313235/makerdao-mkr-sky-dai-stablecoin-usds)), the Sky.money app, token rewards, and a "Stars" structure of semi-autonomous growth vehicles: Spark first, then Grove and Keel.

## Where its users come from

Historically, the channel was every DeFi venue that accepted DAI. Since the rebrand it has been the Sky.money consumer app, sUSDS savings on several chains, and the Stars, each covering its own vertical. In December 2025, **Keel**, a Sky-ecosystem agent deploying USDS reserves, launched the **"Tokenization Regatta"** with the Solana Foundation. It is a $500M public RFP to seed Solana-native RWAs ([KuCoin](https://www.kucoin.com/news/flash/keel-launches-500m-tokenization-regatta-to-boost-solana-s-rwa-market)). The organizers say they had talks with more than 40 institutions and issuers ([FF News](https://ffnews.com/newsarticle/keel-opens-the-tokenization-regatta-injecting-500m-into-real-world-assets-on-solana/)). The idea is to pay issuers to build markets that settle in USDS.

## Where it stood by mid-2026

Results are mixed (time-sensitive). USDS grew, but mostly next to DAI instead of replacing it. In the first quarter of 2025 USDS jumped from $1.3B to $4.4B while DAI slipped from $4.0B to $3.8B. Combined supply then stalled at $8.1B through the second quarter, and by late August DAI had grown back to $4.7B, ahead of USDS ([DefiLlama history](../../data/snapshots/2026-12-29-history-checks.csv)). One year after the rebrand, [Blockworks](https://blockworks.co/news/sky-dao-adoption) called the adoption story "mixed". USDS then climbed to $8.95B on 1 April 2026. DAI only slipped after exchanges started converting balances: [Binance in April 2026](https://www.chaincatcher.com/en/article/2257589), [Coinbase from 4 May](https://crypto.news/coinbase-to-delist-dai-stablecoin-as-may-deadline-approaches/). DAI itself still exists and does not expire. Two years after launch, DefiLlama still counts $3.7B of DAI, and the Ethereum contract shows 4.29B including DAI held inside Sky's own contracts ([Appendix D](../appendix-d-onchain-proof.md)). Which revenue you quote matters: DefiLlama shows $187M of protocol revenue in the year to 29 December 2026, but only $57M reached token holders ([revenue](https://api.llama.fi/summary/fees/sky?dataType=dailyRevenue), [holders](https://api.llama.fi/summary/fees/sky?dataType=dailyHoldersRevenue)).

## Update: December 2026

Where the two disagree, trust this section over the text above. [Appendix E](../appendix-e-claim-audit.md) shows how each source was checked.

- **USDS lost 39% of its supply in a day, then won back most of the loss.** Supply went from $5.24B on 19 November 2026 to $3.21B on 20 November, and was back at $4.76B on 29 December ([DefiLlama](https://stablecoins.llama.fi/stablecoin/209), confirmed in [Appendix D](../appendix-d-onchain-proof.md)). It followed an Inca Digital report linking about $518M of swaps through Sky's Peg Stability Module to flagged wallets ([Yahoo Finance](https://finance.yahoo.com/markets/crypto/articles/sky-usds-supply-drops-2-111506819.html)). Sky disputes the framing. It put the flagged share at about 0.03% of all-time PSM volume, while its risk adviser said under 0.06%. The second matches the figures: $518M of $968B is 0.054% ([BigGo Finance](https://finance.biggo.com/news/3a21f7b0-e86a-416a-aba1-6e6fff25ecde)). The peg held.
- **It is still well below its peak.** USDS topped out at $8.95B on 1 April 2026. On Ethereum, 71% of USDS now sits in sUSDS earning the savings rate ([Appendix D](../appendix-d-onchain-proof.md)), so most demand is for yield.
- **The quarter before was strong.** Q3 net revenue was $37.19M, the sixth positive quarter in a row ([Sky Q3 report](https://insights.skyeco.com/insights/sky-ecosystem-q3-2026-quarterly-report)). The report gives USDS supply as $9.70B, while DefiLlama shows $6.67B on 30 September. That gap is unexplained.
- **Its other allocator is lending to institutions.** Grove, Spark's sister project, opened a $500M credit facility with Galaxy on 15 July 2026, with $375M drawn by the end of September. Galaxy also put $100M of sUSDS on its own balance sheet ([Sky, September update](https://insights.skyeco.com/insights/sky-ecosystem-september-financial-operational-update)).
- **Holders now get a direct share.** Stage 2 of the buyback framework was approved on 13 August, and the first burn removed 2.86M SKY on 13 September (same report).
- **No results found for Keel's Tokenization Regatta.** Everything located describes the December 2025 launch. Treat the $500M as announced, not deployed.

## What to learn from it (our view)

- Being the default asset is one of the strongest moats in DeFi, and a rebrand puts it at risk. A contract can convert tokens, but people's habits and the venues that take DAI as collateral change slowly and at a cost.
- Stablecoins compete on where they circulate, not on brand perception.
- Governance complexity costs you users. Each extra layer they have to understand loses some of them.
- A stablecoin's distribution can reverse in a day. Honoring every redemption at $1 is what let most of it come back.
