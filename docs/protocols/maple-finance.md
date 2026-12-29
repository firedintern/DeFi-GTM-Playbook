---
protocol: Maple Finance
category: Institutional credit
tvl_snapshot: "$1.8B (29 Dec 2026 DefiLlama; $2.0B on 10 July 2026, same method)"
gtm_archetype: Institution-first + retail wrapper
main_channels: Delegates' networks; Syrup integrations
incentive_style: Points retired; revenue-funded buybacks
---

# Maple Finance: Institutional Credit, Then a Retail Wrapper

## Founding wedge

Maple launched in 2021 as an onchain **institutional capital market**: undercollateralized loans to vetted trading firms and market makers, arranged through "pool delegates," professional credit underwriters who set terms, staked first-loss capital, and earned management and performance fees. The wedge was real: crypto trading firms had huge borrowing demand and no onchain venue priced for creditworthiness rather than overcollateralization.

## Crisis and rebuild (a GTM lesson in itself)

The 2022 bear market exposed the model. Orthogonal Trading's $36M default (post-FTX) and related credit losses hit lenders and nearly killed the protocol (verified; widely reported). The precise GTM reading: **underwriting failure is a GTM failure**. Maple's entire growth loop ran through pool delegates' credibility. Once that broke, the acquisition engine collapsed alongside the balance sheet.

The response was a full reset: Maple 2.0 re-architected around secured, overcollateralized lending, tighter delegate standards, cash-management pools (T-bill yield onchain, 2023), and a compliance-forward institutional posture. Trust had to be re-earned product-first, and institutional demand returned only once the underwriting and collateral model matched the new risk regime.

## GTM & growth levers

- **Syrup (May 2024): the retail wrapper.** syrupUSDC gives permissionless depositors access to Maple's institutional lending yield. It is the inverse of the DeFi mullet: an institution-first protocol adding a DeFi-native distribution layer (verified: Maple announcement, May 28, 2024). Launch used "Drips" points seasons to bootstrap deposits.
- **Incentive architecture is evolving from broad points to targeted, revenue-backed mechanisms.** Maple committed roughly 25% of protocol revenue to SYRUP buybacks, ended inflationary staking rewards, and phased out Drips at end-2025 in favor of targeted, capital-efficient incentives tied to high-impact use cases (verified: Maple's "syrupUSDC and syrupUSDT: Built for Scale" and "Turning Vision into Action" posts; OAK Research quarterlies). This is a textbook transition from the points era to revenue-backed, deflationary GTM.
- **Segment expansion**: BTC yield products, trade-finance and energy-finance diversification, and geographic push into APAC, LATAM, and Europe (per Maple's roadmap; reported).

## Scale (time-sensitive, 2025–2026)

The rebuild shows up in the numbers, but label them carefully. The $4.1–4.6B figures are **Maple's self-reported AUM**, which includes off-chain loan-book value; DeFiLlama-tracked netted TVL is materially lower (~$2.3B), and the leaderboard view used in the [market snapshot](../01-market-snapshot.md) sits between the two depending on inclusion settings. Do not use AUM and TVL interchangeably. Reports also cite roughly 8.5x growth versus early 2025 and over $20B in total originations. Q3/Q4 2025 revenue hit record highs; year-over-year growth rates cluster around 50–150% depending on the period compared (earlier ~500% claims were not corroborated). Multichain deployments on Solana, Plasma, Arbitrum and Base (reported: Maple insights posts, OAK Research Q2/Q3 2025 reports, Bankless Times). Treat exact figures as reported; the direction is well corroborated.

## Distribution channels

Direct institutional BD (borrower and lender relationships; the closest thing to a classic sales motion in this report). **Pool delegates as GTM nodes, beyond underwriting**: each delegate brings its own borrower network and LP base, so Maple grows through delegates' franchises rather than only through the core team. And syrupUSDC/syrupUSDT integrations across DeFi (Pendle markets, money-market collateral listings) for retail reach.

## Update: December 2026

Where this section and the text above disagree, this section is newer. How each source was checked: [Appendix E](../appendix-e-claim-audit.md).

- **The ~25% buyback is out of date.** MIP-021, live since 13 July 2026, pays 10%, 20% or 30% of monthly revenue depending on whether it is under $1.5M, up to $2M, or above ([Maple](https://maple.finance/insights/maple-q3-ecosystem-update)). Q3 buybacks came to 13.6% of revenue ([Alea](https://alearesearch.io/reports/benchmark/maple-q3-2026)), and the November round was $132,832, or 10% ([Phemex](https://phemex.com/news/article/maple-finance-buys-back-132k-worth-of-syrup-with-10-of-november-revenue-106121)). The rate also drops when revenue does, so support weakens in the months it is most needed.
- **AUM and TVL are now 2.7x apart.** Maple reported $4.73B AUM and $4.4M of revenue for Q3 ([Maple](https://maple.finance/insights/maple-q3-ecosystem-update)). DefiLlama shows $1.78B on 29 December ([snapshot](../../data/snapshots/2026-12-29-defillama.csv)). Dates and scope both differ.
- **Lending shrank in the fall.** Loans were $1.67B at the end of September ([Alea](https://alearesearch.io/reports/benchmark/maple-q3-2026)), down 9% from Q2. syrupUSDC assets fell about 12% between 19 October and early November to $2.36B ([CryptoNews](https://cryptonews.net/news/altcoins/33729125/)). The Ethereum syrupUSDC pool contract holds $641M ([Appendix D](../appendix-d-onchain-proof.md)). We could not reconcile the two.

## GTM lessons (inference)

- Credit protocols sell underwriting, and underwriting failures are GTM catastrophes. Risk management is the growth strategy.
- An institution-first protocol can add retail distribution later via a wrapped product (Syrup). The mullet works in both directions.
- Revenue-funded buybacks are the credible version of "token value accrual," and therefore a retention tool. Maple is the clearest quantitative example in this set of the shift from points to revenue-backed incentives.
- A rules-based buyback is more credible than a promised percentage, because holders can predict it. It is also procyclical, so do not sell it as a floor.
