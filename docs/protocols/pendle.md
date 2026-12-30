---
protocol: Pendle
category: Yield tokenization
tvl_snapshot: "$0.47B (29 Dec 2026 DefiLlama; $1.0B on 10 July 2026, same method)"
gtm_archetype: Meta-yield venue
main_channels: Collateral listings; issuer campaigns
incentive_style: Rides others' points; vePENDLE to sPENDLE
---

# Pendle: The Meta-Yield Venue That Monetizes Everyone Else's GTM

## Founding wedge

Pendle launched on mainnet in June 2021 ([Binance Research](https://www.binance.com/research/projects/pendle)), led by TN Lee: tokenize yield itself. Take any yield-bearing asset, wrap it into a standardized yield token (SY), then split it into a Principal Token (PT), which redeems at par at maturity and therefore trades at a discount (a fixed rate, DeFi's zero-coupon bond), and a Yield Token (YT), which captures all the yield the asset generates until maturity. The wedge: DeFi had floating yields everywhere and no way to lock a rate or trade rate expectations. Pendle built the missing interest-rate market, including a custom AMM designed for assets that decay to a known value at expiry.

The origin story matters for GTM. Pendle launched just before the 2022 bear market with almost no product-market fit: TVL never passed $81M before June 2023, and was $4M on 1 June 2022 ([DefiLlama history](../../data/snapshots/2026-12-29-history-checks.csv)). The team kept shipping (V2, Q4 2022). It is the set's best example of surviving until the market produces your use case.

## GTM & growth levers

- **Narrative attach, twice.** The first breakout came from the 2023 LST narrative (stETH pools made fixed-rate ETH staking real). The second, far larger one came from the 2024 points meta. Pendle did not create either wave. It positioned itself as the venue both waves needed.
- **vePENDLE (V2): lock PENDLE up to two years** for gauge voting on emissions, fee share, and boosted LP rewards. A direct descendant of [Curve](curve.md)'s model, complete with its own Convex-style aggregators: Penpie and Equilibria accumulated vePENDLE and resold access to boosts and votes, a miniature Curve Wars one protocol down.
- **Education as GTM.** PT/YT mechanics are hard, so Pendle invested unusually heavily in Pendle Academy, docs, and yield-math content. For complex products, teaching the market is the acquisition motion; every explainer expanded the buyer pool.
- **Listings as distribution.** Each new pool (a new LST, LRT, or stablecoin) imported that asset's community. Pool listings, directed by vePENDLE votes, worked like a stock exchange courting IPOs.

## The points meta symbiosis: PT/YT as everyone else's leverage venue

This is Pendle's version of Curve's CRV/CVX story, and it is the reason Pendle appears in half the other case studies in this report. When points programs took over DeFi GTM ([Ethena](ethena.md)'s Sats, [ether.fi](etherfi.md)'s loyalty points, EigenLayer restaking points), Pendle's split became a points machine. Buy YT and you get all the yield and all the points of the underlying at leverage, for a fraction of the capital: farmers piled in. Buy PT and you get a fixed yield that the exuberance of those same farmers pays for: fixed-income buyers piled in on the other side. The issuers (Ethena, ether.fi) got amplified TVL and deeper campaigns without spending anything extra.

Read that as GTM: Pendle monetized other protocols' incentive programs. Every new points campaign anywhere in DeFi was free demand for Pendle, which made Pendle the index on the incentive meta itself. The numbers followed the meta: TVL went from $234M on 1 January 2024 to $6.72B on 10 June 2024 and $3.65B by the end of that month ([DefiLlama history](../../data/snapshots/2026-12-29-history-checks.csv)), fell hard when airdrop seasons ended, then re-ran the same loop on stablecoin yield in 2025 (sUSDe PTs looping through Aave and Morpho as collateral) from ~$4.25B in May 2025 to a verified $13.39B peak on September 19, 2025. Same machine, new fuel.

The dependency cuts both ways. Pendle's TVL is effectively a derivative of everyone else's incentive cycles: when points enthusiasm or funding rates compress, Pendle drains with them. That is the structural risk the current phase is trying to engineer away.

## Distribution channels

Almost entirely DeFi-native and composability-led: (a) integrations that make PTs productive elsewhere, above all PTs as collateral on Aave and Morpho, which enabled the looping meta and tied three of this report's case studies into one flow; (b) the vePENDLE aggregator layer (Penpie, Equilibria) marketing Pendle yields to their own users; (c) issuer partnerships, where every points-running protocol promoted its own Pendle pools; (d) Citadels, the institutional and non-EVM expansion track aimed at TradFi fixed-income desks and new ecosystems; and (e) Boros (2025), extending yield trading to perp funding rates, launched on Arbitrum on 5 August 2025 ([OAK Research](https://oakresearch.io/en/analyses/innovations/boros-funding-rate-futures-on-pendle)).

## Current phase & honest assessment (time-sensitive)

The drawdown is ongoing, and the numbers deserve precision because they are the whole story. From the verified $13.39B peak (September 19, 2025), TVL fell to $3.78B by mid-January 2026, kept falling through H1 2026 to $1.45B by June 1, and sat at $1.0B on 10 July ([DefiLlama history](../../data/snapshots/2026-12-29-history-checks.csv)). That was already more than 90% off peak, in the same class as Curve's ~95%, and for the same structural reason: a venue priced off other protocols' incentive cycles decays when those cycles turn. In relative terms, current TVL sits closer to the January 2024 pre-points base ($234M) than to the peak.

The responses are visible but, and this is the honest part, not yet proven. Boros diversifies the underlying from points and staking yield toward perp funding rates, a market that exists in every regime. Citadels courts institutional fixed-income demand, which is cycle-agnostic. And in January 2026 Pendle replaced vePENDLE with sPENDLE, which swaps multi-year locks for a 14-day withdrawal period ([The Block](https://www.theblock.co/post/386255/pendle-retires-vependle-multi-year-lockups-as-spendle-staking-goes-live)), part of the industry-wide retreat from rigid multi-year ve-locks (see [synthesis](../15-synthesis.md#archetypes-not-fully-covered-here)). But the decline continued for months after all three moves shipped, so the cycle-agnostic leg cannot yet be called load-bearing. Pendle remains the default venue for fixed rates and yield trading onchain. Whether fixed income becomes the durable base under a business built on incentive surf is an open question, and readers should re-pull the live figure before relying on this section.

## Update: December 2026

Where this section and the text above disagree, this section is newer. How each source was checked: [Appendix E](../appendix-e-claim-audit.md).

- **TVL is $474M, 96% below the peak** and less than half its 10 July level ([TVL history](../../data/snapshots/2026-12-29-tvl-history.csv)). The July edition pointed to a 30-day uptick as a possible turn. It was not one.
- **The business shrank less than TVL.** Pendle says Q4 fees fell about 17%, less than half the market's drop, and buybacks ran at about 7x emissions ([BeInCrypto](https://beincrypto.com/pendle-shares-q4-2026-update/)). DefiLlama tracks about $0.5M of revenue over 30 days ([snapshot](../../data/snapshots/2026-12-29-defillama.csv)).
- **Boros is growing but does not carry the business.** Open interest hit a record $437.8M on 26 November, and Boros supplied 11% of Q4 fees (same source).
- **Citadels has names attached.** Markets on funds from Janus Henderson, Franklin Templeton and Partners Group are live (same source).
- **Lock-free staking replaced a model Pendle said few people used.** It blamed long lock-ups and complexity for vePENDLE's low adoption ([Cointelegraph](https://cointelegraph.com/news/pendle-replace-governance-token-after-lack-adoption)). About a third of supply is now staked across both systems (Q4 update). The sPENDLE token itself has 27.6M in supply ([Appendix D](../appendix-d-onchain-proof.md)). The rest of the reported 92M should be converted vePENDLE, which is non-transferable. That split is not verified.

## GTM lessons (inference)

- Position as the venue for other protocols' growth spend. The strongest version of composability-as-distribution after Curve's: let everyone else's marketing budget be your order flow.
- Survive until the market produces your use case. Two years of near-zero traction preceded the breakout; shipping through the bear was the moat.
- For complex products, education is the funnel. Pendle Academy did what ads could not.
- If your TVL is a derivative of someone else's incentives, build the cycle-agnostic leg (Boros, Citadels) before the cycle turns, not after, and treat a post-launch uptick as one data point, not proof. Same lesson as Curve's crvUSD, attempted earlier in the decay curve.
- TVL is the wrong scoreboard for a venue. Judge Pendle on fees and open interest, which fell far less than deposits.
