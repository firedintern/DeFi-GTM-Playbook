# Market Snapshot (DefiLlama, 29 December 2026)

**Global context.** DeFi TVL dropped to about [$56.4B on 6 December 2026](https://cryptobriefing.com/defi-tvl-falls-lowest-since-2024/), the lowest since early 2024, from a peak of roughly $167-172B in October 2025. ETH's price fell hard over the same period, so much of the drop is repricing and not withdrawals. DefiLlama's daily series puts the low at $55.8B on 6 December and the latest reading at $59.7B. The July edition quoted $130-180B, which does not match that series ($71.5B in mid-July).

The case for this protocol set has not changed: TVL and revenue are concentrated, and sustainable fees come from lending, liquid staking, and stablecoin/RWA rails rather than long-tail yield farms (reported: Yellow Research, iBuidl 2026 analyses).

| Protocol | Category | TVL 10 Jul 2026 | TVL 29 Dec 2026 | Change | Peak | Primary GTM motion | Signature tactic |
|---|---|---|---|---|---|---|---|
| [Lido](protocols/lido.md) | Liquid staking | $16.0B | $14.8B | -8% | $42.5B (2025-08) | Liquidity-first + integrations | Subsidized Curve stETH/ETH pool |
| [Aave](protocols/aave.md) | Lending | $12.8B | $13.9B | +9% | $45.8B (2025-10) | Product innovation + embedded distribution | Pivot from P2P; wallet/fintech integrations |
| [Hyperliquid](protocols/hyperliquid.md) (b) | Perps exchange | $5.9B | $7.1B | +20% | $9.1B (2026-09) | Own venue, then opened to builders | Self-funded airdrop; HIP-3 markets |
| [Morpho](protocols/morpho.md) | Lending infra | $7.0B | $8.8B | +25% | $11.6B (2026-11) | B2B "DeFi mullet" | Powering Coinbase loans; curator ecosystem |
| [JustLend](protocols/justlend.md) | Lending (Tron) | $3.4B | $5.4B | +62% | $9.3B (2024-12) | Ecosystem-default status | Official Tron lender; energy rental |
| [Ethena](protocols/ethena.md) | Synthetic dollar | $4.5B | $5.4B | +20% | $15.0B (2025-10) | Points + CEX distribution | Shards/Sats campaigns; native yield |
| [Sky (MakerDAO)](protocols/sky-maker.md) | Stablecoin (CDP) | $6.1B | $4.6B | -24% | $19.8B (2021-12) | Default-asset network effects | DSR yield pass-through; Endgame subDAOs |
| [Spark](protocols/spark.md) | Capital allocator | $4.6B | $3.9B | -16% | $8.7B (2025-10) | Parent-capital seeding | Sky liquidity; Ignition airdrop |
| [Ondo Finance](protocols/ondo-finance.md) | RWA / treasuries | n/a | ~$3.6B (a) | n/a | n/a | Institutional, compliance-first | Jurisdiction-segmented products |
| [ether.fi](protocols/etherfi.md) | Restaking / neobank | $3.1B | $3.5B | +12% | $12.8B (2025-08) | Narrative surfing + points | Double-points meta; neobank pivot |
| [EigenCloud](protocols/eigencloud.md) | Restaking | $4.7B | $3.2B | -32% | $22.1B (2025-08) | Category creation + points | Deposit caps; LRTs as salesforce |
| [Uniswap](protocols/uniswap.md) | DEX | $3.0B | $2.6B | -12% | $10.2B (2021-05) | Developer-first, permissionless | Retroactive UNI airdrop |
| [Maple Finance](protocols/maple-finance.md) | Institutional credit | $2.0B | $1.8B | -13% | $3.2B (2025-10) | Institution-first, then retail wrapper | Pool delegates; revenue-funded buybacks |
| [Curve](protocols/curve.md) | DEX (stableswap) | $1.2B | $0.89B | -28% | $24.3B (2022-01) | Incentive-market GTM | veCRV gauges; Curve Wars / CVX |
| [Pendle](protocols/pendle.md) | Yield tokenization | $1.0B | $0.47B | -54% | $13.4B (2025-09) | Meta-yield venue GTM | PT/YT; rides everyone's points |

**How to read this.** Both dates use DefiLlama's own history for each protocol, which removes overlap between a protocol's products and leaves out borrowed funds. Changes include token price moves.

**Some July figures were on a different basis.** The July edition showed Aave at $23.3B, Morpho at $10.8B and Maple at $4.1B. For Aave, that matches TVL plus borrowed funds ($12.8B + $10.3B). The other two look like the same issue. Use this table instead.

- (a) DefiLlama's feed has no history for Ondo. This is [Bitquery's on-chain count](https://bitquery.io/investigations/ondo-finance-tokens-onchain) across 14 chains, at the end of 19 November.
- (b) Mostly trader collateral, so it is not comparable with lending or staking deposits. Fees and open interest are better measures.
- Maple also reports $4.73B of AUM for Q3 2026, which is a different measure.

**Raw data**

- [2026-12-29-tvl-history.csv](../data/snapshots/2026-12-29-tvl-history.csv): the numbers above. Rebuild it with `python3 scripts/snapshot_tvl.py --base 2026-07-10 --end 2026-12-29`.
- [2026-12-29-defillama.csv](../data/snapshots/2026-12-29-defillama.csv): TVL, fees and revenue by product, from [a public daily mirror](https://github.com/MopMeep/defillama-protocols/tree/eac1d2c743c2358e5523fa0af31215dc84c9eee2) of DefiLlama's API. It leaves out products under $500K.

Rankings exclude Binance staked ETH, Securitize, Circle, and Tether Gold (see [Appendix A](appendix-a-methodology.md)).
