---
protocol: Curve
category: DEX (stableswap)
tvl_snapshot: "$0.89B (29 Dec 2026 DefiLlama; $1.2B on 10 July 2026, same method)"
gtm_archetype: Marketplace for token rewards
main_channels: Pool integrations; bribe market
incentive_style: Gauge-directed emissions
---

# Curve: Selling its own token rewards, and the market that grew around them

## The problem it solved first

Michael Egorov launched Curve in early 2020 as an AMM for like-priced assets (stablecoins, and later stETH/ETH), with far lower slippage than constant-product designs. That made Curve the default venue for stable-asset liquidity. The 3pool (DAI/USDC/USDT) became early DeFi's liquidity hub, and the stETH/ETH pool is where [Lido](lido.md) bought its credibility. Curve is one of the oldest protocols in this set, and a whole GTM mechanic started here.

## How it grew

- **CRV launch (August 2020), no points, no seasons.** LPs received continuous emissions. An anonymous user deployed the (public) contracts early and the team accepted the launch ([The Block](https://www.theblock.co/linked/74915/defi-project-curve-governance-token-launch-anonymous-developer), [Cointelegraph](https://cointelegraph.com/news/anonymous-developer-deploys-curve-contracts-forcing-early-launch)).
- **veCRV: lock your tokens to earn more.** Lock CRV up to 4 years for voting power, a share of trading fees, and up to 2.5x boosted LP rewards ([Curve docs](https://docs.curve.finance/user/vecrv/faq)). Locking shrinks the float and favors holders who are committed. Every later ve-system copied this template.
- **The gauge system matters most.** Weekly gauge votes direct CRV emissions across pools. Curve sells the decision about where its liquidity incentives go instead of making it. That one choice turned emissions from an expense into a marketplace.
- **The consequence:** any protocol that needed deep stable liquidity (every stablecoin issuer, every LST) had to acquire veCRV influence. Customers became token buyers, and wanting distribution meant wanting CRV. No other protocol in this report made its customers do its BD so completely.

```
Curve growth loop: sell the emissions decision, not the emissions

1. CRV emissions to LPs, directed weekly by gauge votes
        -> 2. Protocols needing deep stable liquidity must acquire veCRV influence
        -> 3. Customers become CRV/veCRV buyers (demand for distribution = demand for CRV)
        -> 4. Convex industrializes accumulation (cvxCRV, vlCVX); bribe markets (Votium, Hidden Hand) let
             protocols rent votes instead of buying tokens outright
        -> 5. Deepest, most liquid stable pools attract the next stablecoin/LST launch
        -> loops back to 1, but value increasingly accrues to Convex's interface, one layer up
```

## The Curve Wars, and why CRV and CVX move together

In 2021 protocols raced to accumulate veCRV, and Convex ([launched May 2021](https://curve.substack.com/p/may-17-2021-convex-functions-)) did it at scale. Depositors give Convex their CRV and get cvxCRV (liquid and yield-bearing), while Convex locks the CRV forever. LPs stake through Convex to get boosted yields without locking anything themselves. Convex accumulated about half of all veCRV (54.9% on 29 December 2026, read from the contract, [Appendix D](../appendix-d-onchain-proof.md)), which made CVX the meta-governance asset: vote-locked CVX (vlCVX) directs how Convex's veCRV votes.

CVX is effectively a leveraged claim on CRV governance. One locked CVX directs a share of Convex's veCRV votes, so CVX's market value tracked the value of the emissions it could direct. Protocols paid vlCVX and veCRV voters per vote through markets like Votium and Hidden Hand instead of buying tokens outright, and that bribe yield anchored demand for CVX the way interest rates anchor a currency. A single Votium round paid a record $21M in April 2022 ([Curve newsletter](https://curve.substack.com/p/april-5-2022-the-audit-trail-)). At the peak of the Curve Wars, bribes were the most capital-efficient way to rent stablecoin liquidity in DeFi. When emissions value fell, bribe yield fell, and CVX repriced with it. CRV and CVX are one economic system priced at two layers.

Curve outsourced its own BD twice: first to token buyers (the Curve Wars), then to an aggregator built on top (Convex), which captured the interface to Curve's own incentive market. [Lido](lido.md)'s early Curve subsidies went into this same system.

## Where its users come from

Curve's channels are almost all inside DeFi: pool integrations (every stablecoin or LST launch needed a Curve pool to be credible), aggregator routing, and the bribe market, a self-service channel for third parties that was unique to Curve. The gauge vote did the work of a sales team. Outside protocols did the selling, paid the incentives, and competed for the outcome.

## Where it stood in July 2026

TVL was $1.2B on 10 July 2026, down from a peak of $24.3B on 5 January 2022 ([TVL history](../../data/snapshots/2026-12-29-tvl-history.csv)). That is a 95% drawdown. Only [Pendle](pendle.md) has fallen as far. Two separate failures of trust contributed: (1) the July 2023 Vyper reentrancy exploit ($61.7M by [DefiLlama's count](https://api.llama.fi/hacks), up to about $70M in press reports), a security failure; (2) the founder's personal CRV-collateralized loans, a key-person financial failure. The founder had borrowed heavily across lending markets against his own CRV stack, so a falling CRV price threatened forced liquidations that would cascade through the pools Curve depended on. He reportedly sold 72M CRV at $0.40 in private deals to pay debt down ([The Block](https://www.theblock.co/post/243056/michael-egorov-has-so-far-sold-72-million-crv-tokens-in-otc-deals)). One person's debts had damaged the protocol's credibility.

The ve model itself is also aging (see [synthesis](../15-synthesis.md#approaches-we-dont-fully-cover)): emissions-priced liquidity is losing to revenue-backed and embedded models. crvUSD (2023, with LLAMMA soft liquidations) and lending products brought in revenue beyond swap fees, but late in the emissions cycle. Circulating crvUSD peaked at $376M on 14 December 2025 and has since halved to $187M ([DefiLlama](https://stablecoins.llama.fi/stablecoin/110)). Larger figures in circulation count something else (see the December update). Curve is still systemically important for stable pairs, but it now shows how incentive-market GTM decays as well as how powerful it can be.

## Update: December 2026

Where the two disagree, trust this section over the text above. [Appendix E](../appendix-e-claim-audit.md) shows how each source was checked.

- **TVL is $0.89B, 96% below the January 2022 peak** and down 28% since 10 July ([TVL history](../../data/snapshots/2026-12-29-tvl-history.csv)).
- **The crvUSD conflict is mostly solved: people were counting different things.** The contract shows 2.02B crvUSD in existence ([Appendix D](../appendix-d-onchain-proof.md)), but most of that was minted to Curve's own contracts and nobody has borrowed it. Circulating supply is far smaller: about $187M per [DefiLlama](https://stablecoins.llama.fi/stablecoin/110) on 29 December, and $229M on 5 October per [DIA](https://www.diadata.org/map/global-stablecoins/stablecoin/crvusd/), which counts borrowed crvUSD including Yield Basis debt. crvUSD minting stood at only $37.7M in late August ([Curve, week 34](https://news.curve.finance/curve-best-yields-week-34-2026/)).
- **Convex holds 54.9% of all veCRV**, read from the contract ([Appendix D](../appendix-d-onchain-proof.md)).
- **Bribe markets still run**, at a fraction of 2021 volume ([Levex](https://levex.com/en/blog/curve-wars), secondary).
- **Lending was rebuilt, and has not taken off.** LlamaLend V2 launched on Optimism in June 2026 with a 250,000 OP grant ([The Block](https://www.theblock.co/news/defi/2026-06-10-curve-launches-llamalend-v2-first-optimism-supported-250000-op-token-grant-404144)) and on Ethereum in July ([Curve](https://news.curve.finance/curve-monthly-recap-july-2026/)). It no longer requires crvUSD, and Curve LP tokens can be collateral. TVL was $39M in early November ([DefiLlama](https://api.llama.fi/protocol/curve-llamalend-v2)) and $23M on 29 December ([snapshot](../../data/snapshots/2026-12-29-defillama.csv)).

## What to learn from it (our view)

- Design the token so your customers must accumulate it. Their treasuries become your buyers, and they do all your BD.
- When incentives become a market, expect an aggregator to capture the margin. Convex captured the interface to Curve's own system, and much of the value accrued one layer up.
- A moat paid for in emissions decays. The liquidity that emissions rent leaves when the emissions' value falls. Build the real-revenue engine (crvUSD-style) before the emissions cycle turns.
- Key-person leverage and security failures are GTM failures: both hit the trust that the whole incentive market was built on.
