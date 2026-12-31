---
protocol: Ethena
category: Synthetic dollar
tvl_snapshot: "$5.4B (29 Dec 2026 DefiLlama; $4.5B on 10 July 2026, same method)"
gtm_archetype: Points plus exchanges
main_channels: CEX collateral/pairs; loop venues
incentive_style: Seasonal points on composability loops
---

# Ethena: How points and exchanges grew a new dollar

## The problem it solved first

Ethena opened USDe to the public in early 2024: a "synthetic dollar" backed by staked ETH hedged with short perpetual futures, whose funding-rate income makes the dollar itself yield-bearing (sUSDe, the "Internet Bond"). The yield **is** what draws users in. In a bull market it paid far more than holding USDC, and it felt like using any stablecoin.

## How it grew

- **Seasonal points campaigns.** "Shards" was built to end after three months or at $1B of USDe, whichever came first. Supply passed $1B in mid-March 2024 ([DefiLlama history](../../data/snapshots/2026-12-29-history-checks.csv)) and the campaign closed on 1 April, after about six weeks ([Bitcoin.com](https://news.bitcoin.com/ethena-details-ena-airdrop-for-shard-holders-announces-bitcoin-sats-campaign), [CoinGecko](https://www.coingecko.com/learn/ethena-labs-airdrop-shard-campaign)). On 2 April 750M ENA, 5% of supply, was airdropped ([The Block](https://www.theblock.co/post/285212/ethena-labs-to-airdrop-750-million-ena-tokens-on-april-2)), and the "Sats" seasons began. Points rewarded the highest-leverage behaviors: LPing, locking, and referring.
- **Using USDe in other apps created demand.** Pendle (yield-splitting points leverage), Morpho and Aave (looping sUSDe collateral: borrow against a deposit, redeposit the proceeds, repeat) let farmers multiply their exposure, so each integration added far more TVL than its users' own deposits.
- **Timing**: Ethena launched when people wanted both real yield and points to farm. That was a choice, not luck.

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

## Where its users come from

**Centralized exchanges are Ethena's moat.** [Bybit](https://www.theblock.co/post/292881/bybit-usde) added USDe as collateral and in spot pairs in 2024. [Binance](https://www.theblock.co/news/business/2025-09-09-binance-integrates-ethenas-usde-yield-bearing-collateral-binance-earn-370058) followed in September 2025 with reward-bearing collateral, Earn products and spot pairs, in front of an estimated 280M users. The venues that host Ethena's hedges also distribute its product. Chain expansion follows leverage demand: Hyperliquid, and Solana venues (Jupiter, Kamino).

Ethena also built products for TradFi: iUSDe for fixed-income portfolios, USDtb, launched in December 2024 with BlackRock's BUIDL planned as over 90% of reserves ([The Block](https://www.theblock.co/news/markets/2024-12-16-ethenas-much-anticipated-usdtb-stablecoin-backed-by-blackrocks-buidl-token-goes-live-331013)), and **Converge**, an RWA-focused EVM chain [announced with Securitize](https://www.theblock.co/news/business/2025-03-17-ethena-securitize-launch-converge-new-institutional-grade-evm-tokenization-346665) in March 2025 that has not launched (see the December update). The wrappers hedge against swings in funding rates. The chain does not.

## Update: December 2026

Where the two disagree, trust this section over the text above. [Appendix E](../appendix-e-claim-audit.md) shows how each source was checked.

- **Converge never launched.** It was due in Q2 2025. Terminal Finance, the DEX built for it, gave up in November 2025 after drawing over $280M in pre-launch deposits ([The Block](https://www.theblock.co/post/380815/ethena-incubated-dex-terminal-finance-abandons-launch-after-converge-chain-fails-to-materialize)). No mainnet date was found for 2026. The July edition presented it as a live hedge, which was wrong.
- **A fee switch passed but is not switched on.** The vote closed on 2 September 2026. It sends 95% of the Foundation's net revenue to ENA buybacks once USDe supply reaches $7.5B ([governance forum](https://gov.ethenafoundation.com/t/ena-fee-switch-activation/830)). Onchain supply is 5.08B ([Appendix D](../appendix-d-onchain-proof.md)), so it needs to grow by about 48%.
- **It grew while much of the set shrank.** TVL rose 20% from 10 July to $5.4B, but it is 64% below the $15.0B peak of 3 October 2025 ([TVL history](../../data/snapshots/2026-12-29-tvl-history.csv)).
- **USDtb is a small hedge.** It holds $336M, about 6% of Ethena's total ([snapshot](../../data/snapshots/2026-12-29-defillama.csv)).
- **Ethena now has its own consumer app.** Ethena Pay opened in beta on 1 September 2026 with about 400 users. It is a self-custodial app that holds USDe, settles only on Avalanche, and comes with a Visa card ([CoinMarketCap Academy](https://coinmarketcap.com/academy/article/ethena-pay-goes-live-in-48-countries-with-6percent-yield-and-avax-cashback)). It reached 31 U.S. states on 7 December ([Crypto Economy](https://crypto-economy.com/ethena-pay-expands-to-the-us-with-availability-in-31-states/)). A deal with Wirex is meant to add the UK, Europe and Asia-Pacific from Q1 2027 ([ad-hoc-news](https://ad-hoc-news.de/boerse/news/marktberichte/ethena-usde-price-wirex-partnership-maps-q1-payment-expansion/70697737)).
- **It is growing fast from a small base, with subsidized rewards.** Accounts held $45M on 29 December ([snapshot](../../data/snapshots/2026-12-29-defillama.csv)), up from $18M on 17 November ([DefiLlama](https://api.llama.fi/protocol/ethena-pay)). That is under 1% of USDe, and the USDe in it is already counted in Ethena's TVL. Card spending reportedly passed $10M by 4 December ([ad-hoc-news](https://www.ad-hoc-news.de/boerse/news/marktberichte/ethena-usde-price-ethena-pay-launches-in-31-us-states/70655653)). Balances earn up to 6%, against 4.75% on sUSDe on 2 December. The extra is a discretionary boost that needs one card purchase a month, plus 4-5% cashback in AVAX. Founder Guy Young said the source of the money beyond USDe's own yield is not being disclosed ([The Block](https://www.theblock.co/news/web3/2026-09-01-ethena-pay-app-avalanche-yield-cashback-413225)).
- **Tether plans to invest.** On 8 December Ethena announced a planned strategic investment from Tether, with an option on up to 3% of ENA supply over the next year. Tether Gold would become the only collateral for USDe's gold trade, and Ethena would launch USDTe, a tokenized credit product ([CoinJournal](https://coinjournal.net/news/ethena-surges-25-following-tether-partnership-as-ena-bulls-target-0-13/)). The amount, valuation and closing date have not been disclosed ([KuCoin](https://www.kucoin.com/blog/ethena-and-tether-partnership-what-is-usdte)), so treat it as announced, not done.

## What to learn from it (our view)

- A product with its own yield markets itself. Points can amplify that value but can't replace it.
- Design points around composability. If you reward the loops, integrations will drive the growth.
- Distribution partners who profit from your success (CEXs earning on USDe pairs and collateral) beat paid placement. The caveat is that yield depends on funding rates, so it is cyclical, and the TradFi products are the hedge.
- Once your product is common inside other people's venues, your own app can give you direct users. Judge Ethena Pay by who stays when the boost ends.
- Tie the token's value to a growth milestone and the whole community will sell for you. The risk is a milestone that stays out of reach.
