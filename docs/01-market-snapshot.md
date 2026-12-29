# Market Snapshot (DefiLlama, 29 December 2026)

**Global context.** DeFi TVL dropped to about [$56.4B on 6 December 2026](https://cryptobriefing.com/defi-tvl-falls-lowest-since-2024/), the lowest since early 2024, from a peak of roughly $167-172B in October 2025. ETH's price fell hard over the same period, so much of the drop is repricing and not withdrawals. The July edition quoted $130-180B, which included staking and double counting. The two are not comparable.

The case for this protocol set has not changed: TVL and revenue are concentrated, and sustainable fees come from lending, liquid staking, and stablecoin/RWA rails rather than long-tail yield farms (reported: Yellow Research, iBuidl 2026 analyses).

| Protocol | Category | TVL July 2026 | TVL Dec 2026 | Primary GTM motion | Signature tactic |
|---|---|---|---|---|---|
| [Lido](protocols/lido.md) | Liquid staking | $16.0B | $14.9B | Liquidity-first + integrations | Subsidized Curve stETH/ETH pool |
| [Aave](protocols/aave.md) | Lending | $23.3B | $14.0B | Product innovation + embedded distribution | Pivot from P2P; wallet/fintech integrations |
| [Morpho](protocols/morpho.md) | Lending infra | $10.8B | $8.8B | B2B "DeFi mullet" | Powering Coinbase loans; curator ecosystem |
| [Ethena](protocols/ethena.md) | Synthetic dollar | $4.7B | $5.5B | Points + CEX distribution | Shards/Sats campaigns; native yield |
| [JustLend](protocols/justlend.md) | Lending (Tron) | $3.5B | $5.4B (a) | Ecosystem-default status | Official Tron lender; energy rental |
| [Sky (MakerDAO)](protocols/sky-maker.md) | Stablecoin (CDP) | $6.6B | $4.7B | Default-asset network effects | DSR yield pass-through; Endgame subDAOs |
| [Spark](protocols/spark.md) | Capital allocator | $6.3B | $4.0B (b) | Parent-capital seeding | Sky liquidity; Ignition airdrop |
| [Ondo Finance](protocols/ondo-finance.md) | RWA / treasuries | $3.5B | $3.6B (c) | Institutional, compliance-first | Jurisdiction-segmented products |
| [EigenCloud](protocols/eigencloud.md) | Restaking | $4.8B | $3.2B | Category creation + points | Deposit caps; LRTs as salesforce |
| [ether.fi](protocols/etherfi.md) | Restaking / neobank | $3.2B | $3.1B (d) | Narrative surfing + points | Double-points meta; neobank pivot |
| [Uniswap](protocols/uniswap.md) | DEX | $3.0B | $2.7B | Developer-first, permissionless | Retroactive UNI airdrop |
| [Maple Finance](protocols/maple-finance.md) | Institutional credit | $4.1B | $1.8B (e) | Institution-first, then retail wrapper | Pool delegates; revenue-funded buybacks |
| [Curve](protocols/curve.md) | DEX (stableswap) | $1.3B | $1.0B | Incentive-market GTM | veCRV gauges; Curve Wars / CVX |
| [Pendle](protocols/pendle.md) | Yield tokenization | $1.2B | $0.47B | Meta-yield venue GTM | PT/YT; rides everyone's points |

**Do not turn the two TVL columns into growth rates.** July figures came from a DefiLlama leaderboard view supplied by the research owner, and its inclusion settings were not recorded. December figures add up each protocol's DefiLlama products unless noted. Token prices also moved.

- (a) Staked TRX plus lending. May double-count sTRX used as collateral.
- (b) DefiLlama's Spark page on 26 December. Adding up its products gives $5.8B because they overlap.
- (c) Ondo was missing from the December dataset. This is [Bitquery's on-chain count](https://bitquery.io/investigations/ondo-finance-tokens-onchain) across 14 chains, dated around the start of December.
- (d) Staking product only. Cash, Liquid and Borrowing add up to $0.8B more but may overlap.
- (e) Maple reports $4.73B of AUM for Q3 2026. That is a different measure.

**Raw data:** [data/snapshots/2026-12-29-defillama.csv](../data/snapshots/2026-12-29-defillama.csv) has every product with TVL, fees and revenue. It comes from [a public daily mirror](https://github.com/MopMeep/defillama-protocols/tree/eac1d2c743c2358e5523fa0af31215dc84c9eee2) of DefiLlama's `/protocols` API, captured at 14:56 UTC. The mirror leaves out products under $500K.

Rankings exclude Binance staked ETH, Securitize, Circle, and Tether Gold (see [Appendix A](appendix-a-methodology.md)).
