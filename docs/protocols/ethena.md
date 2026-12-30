---
protocol: Ethena
category: Synthetic dollar
tvl_snapshot: "$5.4B (29 Dec 2026 DefiLlama; $4.5B on 10 July 2026, same method)"
gtm_archetype: Points meta + CEX rails
main_channels: CEX collateral/pairs; loop venues
incentive_style: Seasonal points on composability loops
---

# Ethena: The Points Meta, Perfected

## Founding wedge

Ethena opened USDe to the public in early 2024: a "synthetic dollar" backed by staked ETH hedged with short perpetual futures, whose funding-rate income makes the dollar itself yield-bearing (sUSDe, the "Internet Bond"). The product's native yield **is** the acquisition hook. In a bull market, it paid far more than holding USDC, with stablecoin UX.

## GTM & growth levers

- **Seasonal points campaigns.** "Shards" was built to end after three months or at $1B of USDe, whichever came first. Supply passed $1B in mid-March 2024 ([DefiLlama history](../../data/snapshots/2026-12-29-history-checks.csv)) and the campaign closed at the start of April, after about six weeks ([Bitcoin.com](https://news.bitcoin.com/ethena-details-ena-airdrop-for-shard-holders-announces-bitcoin-sats-campaign), [CoinGecko](https://www.coingecko.com/learn/ethena-labs-airdrop-shard-campaign)). On 2 April 750M ENA, 5% of supply, was airdropped ([The Block](https://www.theblock.co/post/285212/ethena-labs-to-airdrop-750-million-ena-tokens-on-april-2)), and the "Sats" seasons began. Points rewarded the highest-leverage behaviors: LPing, locking, and referring.
- **Composability loops manufactured demand.** Pendle (yield-splitting points leverage), Morpho and Aave (looping sUSDe collateral: borrow against a deposit, redeposit the proceeds, repeat) let farmers multiply exposure. Each integration compounded TVL far beyond one-wallet-one-deposit.
- **Narrative timing**: positioned exactly at the intersection of real-yield demand and points-farming appetite. The timing was a lever, not luck.

```
Ethena growth loop: native yield, points, CEX rails

1. Native yield (funding-rate basis trade, sUSDe)
        -> 2. Points seasons (Shards, then Sats; rewards loops)
        -> 3. Composability loops (Pendle, Morpho, Aave looping)
        -> 4. CEX distribution (Binance, Bybit collateral + pairs)
        -> 5. USDe supply grows ($1B by March 2024)
        -> 6. Deeper hedge capacity, more yield (scale improves the engine)
        -> loops back to 1

        5 also feeds -> Cyclicality hedge: iUSDe, USDtb (BUIDL),
                         (Converge chain announced, never launched)
```

## Distribution channels

**Centralized exchanges are the moat.** [Bybit](https://www.theblock.co/post/292881/bybit-usde) added USDe as collateral and in spot pairs in 2024. [Binance](https://www.theblock.co/news/business/2025-09-09-binance-integrates-ethenas-usde-yield-bearing-collateral-binance-earn-370058) followed in September 2025 with reward-bearing collateral, Earn products and spot pairs, in front of an estimated 280M users. The venues that host Ethena's hedges also distribute its product. Chain expansion follows leverage demand: Hyperliquid, and Solana venues (Jupiter, Kamino).

TradFi wrappers extend the ladder: iUSDe for fixed-income portfolios, USDtb, launched in December 2024 with BlackRock's BUIDL planned as over 90% of reserves ([The Block](https://www.theblock.co/news/markets/2024-12-16-ethenas-much-anticipated-usdtb-stablecoin-backed-by-blackrocks-buidl-token-goes-live-331013)), and **Converge**, an RWA-focused EVM chain [announced with Securitize](https://www.theblock.co/news/business/2025-03-17-ethena-securitize-launch-converge-new-institutional-grade-evm-tokenization-346665) in March 2025 that has not launched (see the December update). The wrappers are the hedge against funding-rate cyclicality. The chain is not.

## Update: December 2026

Where this section and the text above disagree, this section is newer. How each source was checked: [Appendix E](../appendix-e-claim-audit.md).

- **Converge never launched.** It was due in Q2 2025. Terminal Finance, the DEX built for it, gave up in November 2025 after drawing over $280M in pre-launch deposits ([The Block](https://www.theblock.co/post/380815/ethena-incubated-dex-terminal-finance-abandons-launch-after-converge-chain-fails-to-materialize)). No mainnet date was found for 2026. The July edition presented it as a live hedge, which was wrong.
- **A fee switch passed but is not switched on.** The vote closed on 2 September 2026. It sends 95% of the Foundation's net revenue to ENA buybacks once USDe supply reaches $7.5B ([governance forum](https://gov.ethenafoundation.com/t/ena-fee-switch-activation/830)). Onchain supply is 5.08B ([Appendix D](../appendix-d-onchain-proof.md)), so it needs to grow by about 48%.
- **It grew while much of the set shrank.** TVL rose 20% from 10 July to $5.4B, but it is 64% below the $15.0B peak of 3 October 2025 ([TVL history](../../data/snapshots/2026-12-29-tvl-history.csv)).
- **USDtb is a small hedge.** It holds $336M, about 6% of Ethena's total ([snapshot](../../data/snapshots/2026-12-29-defillama.csv)).

## GTM lessons (inference)

- A product with native yield markets itself. Points amplify value; they don't substitute for it.
- Design points around composability. Reward the loops, and integrations become the growth engine.
- Distribution partners who profit from your success (CEXs earning on USDe pairs and collateral) beat paid placement. Sustainability caveat: funding-rate dependence makes yield cyclical; the TradFi product line is the hedge.
- Tie token value to a scale milestone and the whole community sells growth for you. The risk is a milestone that stays out of reach.
