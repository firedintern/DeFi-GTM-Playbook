---
protocol: Sky (MakerDAO)
category: Stablecoin (CDP)
tvl_snapshot: "$4.6B (29 Dec 2026 DefiLlama; $6.1B on 10 July 2026, same method)"
gtm_archetype: Monetary distribution
main_channels: Collateral status; Stars; savings rates
incentive_style: Revenue-funded yield (DSR)
---

# Sky (MakerDAO): The Power and Peril of Being the Default

## Founding wedge

MakerDAO launched DAI in 2017: the first decentralized, overcollateralized stablecoin. Its GTM was **composability itself**. DAI became the default unit of account in early DeFi, the asset in Curve's 3pool and collateral everywhere. Maker never ran liquidity mining in its formative years. Demand came from DAI's usefulness and from CDPs enabling leverage.

## GTM & growth levers

- **Monetary distribution, not marketing.** Sky competes by shaping where its stable units are held, borrowed, and reused. Yield pass-through (the Dai Savings Rate), reserve deployment, and ecosystem seeding move circulation directly. Clearest demonstration: the Enhanced DSR at 8% (Aug 2023), funded by RWA revenue, drove rapid supply growth.
- **RWA pioneer.** From 2022 Maker deployed billions of reserves into T-bills, converting a high-rate macro environment into a revenue engine that subsidizes growth. Revenue-backed incentives outlast emissions-backed ones.
- **Endgame restructuring**: the 2024 rebrand to Sky introduced USDS/SKY (1 MKR = 24,000 SKY), the Sky.money app, Sky Token Rewards, early-migration bonuses (reported variously as 1.25x rewards or a doubled Sky Savings Rate; sources conflict on the exact multiplier), and a "Stars" structure of semi-autonomous growth vehicles: Spark first, then Grove and Keel.

## Distribution channels

Historically: every DeFi venue that accepted DAI. In the Sky era: the Sky.money consumer app, sUSDS savings distributed cross-chain, and Stars as vertical-specific channels. The most distinctive recent move: in December 2025, **Keel**, a Sky-ecosystem agent deploying USDS reserves, launched the **"Tokenization Regatta"** with the Solana Foundation. It is a $500M public RFP to seed Solana-native RWAs (reported to raise Solana RWA TVL ~60%), with 40+ asset managers reportedly responding and up to $2.5B earmarked over time (verified as announced: Chainwire, Solana Compass; response figures are the organizers' claims). This is capital-as-GTM at ecosystem scale: paying issuers to build markets where USDS becomes the settlement asset.

## Current phase & honest assessment

Results are mixed (time-sensitive). The transition was slow at first: combined DAI+USDS supply was roughly flat through mid-2025 and DAI demand briefly resurged, showing how slowly preference migrates even when tokens do. Momentum then shifted: USDS grew strongly (~86% YTD by the 2026 reporting) while DAI declined as exchanges converted balances: [Binance in April 2026](https://www.chaincatcher.com/en/article/2257589), [Coinbase from 4 May](https://crypto.news/coinbase-to-delist-dai-stablecoin-as-may-deadline-approaches/). DAI itself still exists and does not expire. On revenue, be precise about the metric: trailing-12-month total protocol revenue is ~$240M, but the share paid out to token holders is ~$85M, roughly 2.8x lower. Sky remains top-5 ($6.6B TVL), but Endgame's complexity is widely cited as a drag on adoption (Blockworks).

## Update: December 2026

Where this section and the text above disagree, this section is newer. How each source was checked: [Appendix E](../appendix-e-claim-audit.md).

- **USDS lost 39% of its supply in a day, then won back most of the loss.** Supply went from $5.24B on 19 November 2026 to $3.21B on 20 November, and was back at $4.76B on 29 December ([DefiLlama](https://stablecoins.llama.fi/stablecoin/209), confirmed in [Appendix D](../appendix-d-onchain-proof.md)). It followed an Inca Digital report linking about $518M of swaps through Sky's Peg Stability Module to flagged wallets ([Yahoo Finance](https://finance.yahoo.com/markets/crypto/articles/sky-usds-supply-drops-2-111506819.html)). Sky disputes the framing. It put the flagged share at about 0.03% of all-time PSM volume, while its risk adviser said under 0.06%. The second matches the figures: $518M of $968B is 0.054% ([BigGo Finance](https://finance.biggo.com/news/3a21f7b0-e86a-416a-aba1-6e6fff25ecde)). The peg held.
- **It is still well below its peak.** USDS topped out at $8.95B on 1 April 2026. On Ethereum, 71% of USDS now sits in sUSDS earning the savings rate ([Appendix D](../appendix-d-onchain-proof.md)), so most demand is for yield.
- **The quarter before was strong.** Q3 net revenue was $37.19M, the sixth positive quarter in a row ([Sky Q3 report](https://insights.skyeco.com/insights/sky-ecosystem-q3-2026-quarterly-report)). The report gives USDS supply as $9.70B, while DefiLlama shows $6.67B on 30 September. That gap is unexplained.
- **Holders now get a direct share.** Stage 2 of the buyback framework was approved on 13 August, and the first burn removed 2.86M SKY on 13 September (same report).
- **No results found for Keel's Tokenization Regatta.** Everything located describes the December 2025 launch. Treat the $500M as announced, not deployed.

## GTM lessons (inference)

- Being the default asset is one of the strongest moats in DeFi, and a rebrand puts it at risk. Adoption lives in habit, collateral conventions and mental models, and those migrate slowly and expensively, not by contract.
- Stablecoin GTM is monetary distribution: compete by shaping circulation, not brand perception.
- Governance complexity is a GTM tax. Every layer users must understand narrows the funnel.
- A stablecoin's distribution can reverse in a day. Honoring every redemption at $1 is what let most of it come back.
