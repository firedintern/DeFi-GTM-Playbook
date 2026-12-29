---
protocol: Ethena
category: Synthetic dollar
tvl_snapshot: "$5.5B (29 Dec 2026, DefiLlama; was $4.7B in July 2026)"
gtm_archetype: Points meta + CEX rails
main_channels: CEX collateral/pairs; loop venues
incentive_style: Seasonal points on composability loops
---

# Ethena: The Points Meta, Perfected

## Founding wedge

Ethena launched USDe in February 2024: a "synthetic dollar" backed by staked ETH hedged with short perpetual futures, whose funding-rate income makes the dollar itself yield-bearing (sUSDe, the "Internet Bond"). The product's native yield **is** the acquisition hook. In a bull market, sUSDe paid double-digit APY with stablecoin UX.

## GTM & growth levers

- **Seasonal points campaigns.** "Shards" ran until USDe hit $1B supply (April 1, 2024, under two months). The ENA airdrop followed the next day, and "Sats" seasons continued through Season 5+. Points rewarded the highest-leverage behaviors: LPing, locking, and referring.
- **Composability loops manufactured demand.** Pendle (yield-splitting points leverage), Morpho and Aave (looping sUSDe collateral: borrow against a deposit, redeposit the proceeds, repeat) let farmers multiply exposure. Each integration compounded TVL far beyond one-wallet-one-deposit.
- **Narrative timing**: positioned exactly at the intersection of real-yield demand and points-farming appetite. The timing was a lever, not luck.

```
Ethena growth loop: native yield, points, CEX rails

1. Native yield (funding-rate basis trade, sUSDe)
        -> 2. Points seasons (Shards, then Sats; rewards loops)
        -> 3. Composability loops (Pendle, Morpho, Aave looping)
        -> 4. CEX distribution (Binance, Bybit collateral + pairs)
        -> 5. USDe supply grows (fastest stablecoin to $1B+)
        -> 6. Deeper hedge capacity, more yield (scale improves the engine)
        -> loops back to 1

        5 also feeds -> Cyclicality hedge: iUSDe, USDtb (BUIDL),
                         (Converge chain announced, never launched)
```

## Distribution channels

**Centralized exchanges are the moat.** Bybit and Binance listed USDe as margin collateral and spot pairs. The venues that host Ethena's hedges also distribute its product. The Binance embedding alone (reward-bearing collateral, Earn products) exposes USDe to a reported 280M+ registered users; USDe is listed as collateral or spot pairs across most major exchanges (a widely repeated ~60% CEX-market figure could not be independently corroborated). Chain expansion follows leverage demand: Hyperliquid, and Solana venues (Jupiter, Kamino).

TradFi wrappers extend the ladder: iUSDe for fixed-income portfolios, USDtb built with BlackRock's BUIDL, and **Converge**, an RWA-focused EVM chain announced with Securitize in 2025 that has not launched (see the December update). The wrappers are the hedge against funding-rate cyclicality. The chain is not.

## Update: December 2026

Where this section and the text above disagree, this section is newer. How each source was checked: [Appendix E](../appendix-e-claim-audit.md).

- **Converge never launched.** It was due in Q2 2025. Terminal Finance, the DEX built for it, gave up in November 2025 after drawing over $280M in pre-launch deposits ([The Block](https://www.theblock.co/post/380815/ethena-incubated-dex-terminal-finance-abandons-launch-after-converge-chain-fails-to-materialize)). No mainnet date was found for 2026. The July edition presented it as a live hedge, which was wrong.
- **A fee switch passed but is not switched on.** The vote closed on 2 September 2026. It sends 95% of the Foundation's net revenue to ENA buybacks once USDe supply reaches $7.5B ([governance forum](https://gov.ethenafoundation.com/t/ena-fee-switch-activation/830), [Tokenomist](https://tokenomist.ai/research/ethena-bought-out-its-sellers-and-deleted-the-investor-unlock-calendar-the-buyback-replacing-it-arms-at-7-5b-usde)). USDe TVL is $5.08B ([snapshot](../../data/snapshots/2026-12-29-defillama.csv)), so it needs to grow by roughly half. Supply is checked in [Appendix D](../appendix-d-onchain-proof.md).
- **It grew while most of the set shrank**, but it is far below its reported ~$14B peak ([TokenIntel](https://tokenintel.org/research/ethena)).
- **USDtb is a small hedge.** It holds $336M, about 6% of Ethena's total ([snapshot](../../data/snapshots/2026-12-29-defillama.csv)).

## GTM lessons (inference)

- A product with native yield markets itself. Points amplify value; they don't substitute for it.
- Design points around composability. Reward the loops, and integrations become the growth engine.
- Distribution partners who profit from your success (CEXs earning on USDe pairs and collateral) beat paid placement. Sustainability caveat: funding-rate dependence makes yield cyclical; the TradFi product line is the hedge.
- Tie token value to a scale milestone and the whole community sells growth for you. The risk is a milestone that stays out of reach.
