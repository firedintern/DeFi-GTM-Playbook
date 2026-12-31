---
protocol: Lido
category: Liquid staking
tvl_snapshot: "$14.8B (29 Dec 2026 DefiLlama; $16.0B on 10 July 2026, same method)"
gtm_archetype: Liquidity first
main_channels: DeFi integrations; custody workflows
incentive_style: Bridge subsidies (Curve LDO)
---

# Lido: Winning by making staked ETH easy to sell

## The problem it solved first

Lido launched on 20 December 2020 ([Lido](https://blog.lido.fi/lido-development-update-one-month-of-lido/)), weeks after Ethereum's Beacon Chain went live. Staking then required 32 ETH, validator operations, and locked capital indefinitely (withdrawals only arrived in 2023). Lido removed all three constraints at once: pooled staking of any amount, professional node operators, and a liquid receipt token, stETH, accruing rewards daily. What it sold other protocols was **a liquid wrapper they could treat as productive collateral**, so every integration brought Lido new stakers.

## How it grew

- **Subsidize the bridge, not the product.** Lido funded deep stETH/ETH liquidity on Curve with LDO incentives from January 2021. The first round paid 5M LDO, 0.5% of supply, over a month ([Lido forum](https://research.lido.fi/t/incentivizing-curve-steth-liquidity-with-ldo-tech-details/139/7), [Yahoo Finance](https://finance.yahoo.com/news/lido-protocol-does-eth-2-232651262.html)). The DAO's Liquidity Observation Lab formalized and continued this incentive management from around 2023. Deep liquidity made stETH credibly redeemable years before withdrawals existed.
- **Integrations came first.** stETH was pushed as collateral into Aave, Maker, and Terra's Anchor. Each integration brought in another protocol's users and helped make stETH DeFi's default yield-bearing asset.
- **Referral program (July 2021)** paying LDO for referred stake. The proposal set 15 LDO per ETH staked, not per staker, from a 15M LDO pool ([Lido forum](https://research.lido.fi/t/lido-referral-program/715)). Network effects did the rest: deep liquidity attracted integrations, and integrations attracted stake. That took Lido to about 32% of staked ETH in October 2023 ([GSR, via CoinMarketCap](https://coinmarketcap.com/academy/article/lido-daos-staking-dominance)).
- **Backers who added credibility.** LDO launched January 2021 with only a small airdrop to early stakers, 0.4% of supply ([Lido](https://blog.lido.fi/introducing-ldo/)), plus liquidity mining. There was no large retroactive airdrop. VC backing led by Paradigm (2021), joined by Dragonfly, Coinbase Ventures and others, gave Lido credibility while it was still unproven.
- **Decentralizing to answer critics.** The Community Staking Module and Distributed Validator Technology (Obol, SSV) were funded early, to answer the "Lido too big" criticism before it put institutions off.

```
Lido growth loop: liquidity as the product

1. LDO subsidies on Curve stETH/ETH (exit liquidity, DAO funded)
        -> 2. Deep, credible exit liquidity (stETH redeemable pre-withdrawals)
        -> 3. Integrations accept stETH (Aave, Maker, Anchor)
        -> 4. stETH = default yield-bearing ETH (collateral everywhere)
        -> 5. More stake flows to Lido (~32% of staked ETH at peak)
        -> 6. Deeper liquidity, more integrations (network effect compounds)
        -> loops back to 1

        5 also feeds -> Institutional track (2025-26): stVaults -> custody
                         workflows (Anchorage), ETPs and ETFs
```

## Where its users come from

There are two tracks. **Track 1, DeFi-native composability**: money markets, DEX pools, yield aggregators and structured products holding stETH/wstETH as inventory. **Track 2, regulated custody workflows**: Lido V3 "stVaults" (mainnet 30 January 2026) for institutions, ETFs and custodians. Day-one users included Linea and Nansen ([The Block](https://www.theblock.co/news/defi/2026-01-30-lido-stvaults-mainnet-387769)). WisdomTree launched an ETP that holds only stETH ([Lido](https://lido.fi/ldo-hub/reports/h1-2026)). In August 2025 [SEC staff said](https://www.sec.gov/newsroom/press-releases/2025-104-securities-exchange-commission-division-corporation-finance-issues-staff-statement-certain-liquid) that certain liquid staking activities are not securities offerings, which is staff guidance and not a Commission ruling. In July 2026 Anchorage Digital let institutions mint and burn wstETH from regulated custody ([The Block](https://www.theblock.co/news/ecosystems/2026-07-02-anchorage-digital-adds-lido-support-giving-institutions-access-to-wsteth-406587)).

With Anchorage, the product stayed the same and the way institutions reach it changed. That makes Lido the leading example of institutionalization as a distribution upgrade (see [synthesis](../15-synthesis.md)). The SEC staff guidance helped too: it opened the ETP, ETF and stVaults channel that Lido then built products for.

## Update: December 2026

Where the two disagree, trust this section over the text above. [Appendix E](../appendix-e-claim-audit.md) shows how each source was checked.

- **Share of staked ETH keeps falling.** Lido's H1 report shows 21.18% on 30 June 2026, down from 23.93% in January ([Lido](https://lido.fi/ldo-hub/reports/h1-2026)). A tracker read 21.7% (9.61M of 44.26M ETH) on 24 December ([ETHBEAT](https://ethbeat.org/defi/liquid-staking)). The ~32% above is a historical peak. Lido's pooled ETH is checked in [Appendix D](../appendix-d-onchain-proof.md).
- **stVaults are still early.** They held 11.5k ETH on 31 July 2026 ([Lido, August update](https://blog.lido.fi/lido-poolside-recap-tokenholder-update-august-2026/)) and 23.3k on 19 October ([OAK Research](https://oakresearch.io/en/analyses/investigations/lido-lend-one-initiative-too-many-for-lido)), against a 2026 target of 1.05M ETH. In May, Lido said its 2026 targets were no longer achievable ([Lido, May update](https://blog.lido.fi/lido-poolside-recap-tokenholder-update-may-2026/)).
- **Kelp exposure was absorbed.** Lido says EarnETH depositors took no losses, and the DAO gave 2,500 stETH (~$5.7M) to the industry recovery effort ([Lido, May update](https://blog.lido.fi/lido-poolside-recap-tokenholder-update-may-2026/)).
- **Buybacks started.** The LDO accumulation program used 2,320 stETH to buy back 14.8M LDO, and the automated version (NEST) was enacted in August ([Lido, August update](https://blog.lido.fi/lido-poolside-recap-tokenholder-update-august-2026/)).
- **Lido launched a lending market.** Lido Lend went live on 3 December 2026 on a modified fork of Morpho Blue, starting with ETH against wstETH ([CoinAlertNews](https://coinalertnews.com/news/2026/12/03/lido-lend-mainnet-launch)). It held $2.7M on 29 December ([snapshot](../../data/snapshots/2026-12-29-defillama.csv)), against a 2027 target of $200M ([CoinAlertNews](https://coinalertnews.com/news/2026/12/17/lido-eigen-reshape-staking)). OAK Research questions the timing, since Lido's other new products are behind plan ([OAK Research](https://oakresearch.io/en/analyses/investigations/lido-lend-one-initiative-too-many-for-lido)). Token swaps, run by CoW Swap, were added to the Lido app in November ([CoinAlertNews](https://coinalertnews.com/news/2026/11/05/lido-launches-swaps-firelight-protection)).
- **The 2027 plan moves beyond staking.** Proposals from 17 December target 17% of net revenue from non-staking products, up from about 3% in 2026 ([Cryptonomist](https://en.cryptonomist.ch/2026/12/17/lido-dao-2027-proposals/)). Token holders approved the 2027 goals on 21 December with 89% in favor, and the budget request that funds them with 95% ([goals vote](https://snapshot.org/#/lido-snapshot.eth/proposal/0x000e4db1b664d86e6e09aa5fc728e7bece3c416873f3567a60179bf430ec2529), [budget vote](https://snapshot.org/#/lido-snapshot.eth/proposal/0x6b5edfbf6fc7ce76d202a755fa67ffda951ac9079d73a36fb4df89ac5c76c86d)).

## What to learn from it (our view)

- Liquidity attracts more liquidity. Spend incentives on what people doubt (exit liquidity), not where the pitch is already strong.
- Get your receipt token accepted everywhere. Each integration is a distribution channel.
- When retail growth flattens, turn trust into a product (governance safeguards, custody links, decentralization work) to win institutions.
- Being the default does not protect your share. Lido kept its integrations and still lost about a third of its peak share of staked ETH.
