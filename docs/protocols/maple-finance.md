---
protocol: Maple Finance
category: Institutional credit
tvl_snapshot: "$1.8B (29 Dec 2026 DefiLlama; $2.0B on 10 July 2026, same method)"
gtm_archetype: Institutions first, then everyone
main_channels: Delegates' networks; Syrup integrations
incentive_style: Points retired; revenue-funded buybacks
---

# Maple Finance: Loans to institutions, then a product for everyone else

## The problem it solved first

Maple launched in 2021 as an onchain **institutional capital market**, making undercollateralized loans to vetted trading firms and market makers. The loans were arranged by "pool delegates," professional credit underwriters who set terms, staked first-loss capital, and earned management and performance fees. Crypto trading firms wanted to borrow a great deal, and no onchain venue priced loans on creditworthiness instead of overcollateralization.

## The crisis and the rebuild

The 2022 bear market exposed the model. In December 2022, weeks after FTX failed, Orthogonal Trading defaulted on $36M, about 30% of Maple's active loans ([The Block](https://www.theblock.co/post/192097/maple-finance-default-orthogonal-trading)). TVL was already down to $22M ([DefiLlama history](../../data/snapshots/2026-12-29-history-checks.csv)). For Maple, **underwriting failure was a GTM failure**. Its whole growth loop ran on the pool delegates' credibility, and when that broke, new business collapsed along with the balance sheet.

Maple reset completely. Maple 2.0 was rebuilt around secured, overcollateralized lending, tighter delegate standards, cash-management pools (T-bill yield onchain, 2023), and a more compliance-minded institutional posture. The product had to win back trust first, and institutions returned only once the underwriting and collateral model suited the new level of risk.

## How it grew

- **Syrup (May 2024): the retail wrapper.** syrupUSDC gives permissionless depositors access to Maple's institutional lending yield. This is the DeFi mullet in reverse: an institution-first protocol adding DeFi-native distribution ([Maple](https://maple.finance/news/maple-launches-syrup-institutional-yield-unlocked)). Launch used "Drips" points seasons to bootstrap deposits.
- **Incentives moved from broad points to targeted, revenue-backed ones.** In October 2025 token holders voted, with [over 99% in favor](https://gl.app/dao/maple.eth/proposals/0x8151eb49b56770b882e8d9b6affd4a698572fc6eec31001c74bd977f61c84374), to send 25% of protocol revenue to a fund for SYRUP buybacks and end staking rewards ([MIP-019](https://community.maple.finance/t/mip-019-activate-the-ssf-and-sunset-staking/1042), [crypto.news](https://crypto.news/maple-finance-end-syrup-staking-mip-019-vote-2025/)). Maple also said it would phase out Drips at the end of 2025 for more targeted incentives ([Maple](https://maple.finance/insights/syrupusdc-and-syrupusdt-built-for-scale)). Maple is a textbook case of moving from points to deflationary buybacks funded by revenue.
- **New segments**: BTC yield products, trade and energy finance, and a push into APAC, LATAM, and Europe (per Maple's roadmap; reported).

## How big it got (2025-2026)

The rebuild shows up in the numbers, but there are two sets of them. Figures above $4B are **Maple's self-reported AUM**, which includes offchain loan-book value. DefiLlama's TVL is far lower. The two are not interchangeable. On DefiLlama, TVL went from $265M on 1 January 2025 to $2.5B at year-end, about 9x, and revenue from $2.8M in 2024 to $12.4M in 2025 ([DefiLlama history](../../data/snapshots/2026-12-29-history-checks.csv)). Lifetime originations passed $25B by September 2026 ([Alea](https://alearesearch.io/reports/benchmark/maple-q3-2026)).

## Where its users come from

Maple sells directly to institutional borrowers and lenders, the closest thing to a classic sales motion in this report. **Pool delegates also bring in business**: each has its own borrower network and LP base, so growth does not depend only on the core team. Retail comes through syrupUSDC and syrupUSDT integrations across DeFi (Pendle markets, money-market collateral listings).

## Update: December 2026

Where the two disagree, trust this section over the text above. [Appendix E](../appendix-e-claim-audit.md) shows how each source was checked.

- **The ~25% buyback is out of date.** MIP-021, live since 13 July 2026, pays 10%, 20% or 30% of monthly revenue depending on whether it is under $1.5M, up to $2M, or above ([Maple](https://maple.finance/insights/maple-q3-ecosystem-update)). Q3 buybacks came to 13.6% of revenue ([Alea](https://alearesearch.io/reports/benchmark/maple-q3-2026)), and the November round was $132,832, or 10% ([Phemex](https://phemex.com/news/article/maple-finance-buys-back-132k-worth-of-syrup-with-10-of-november-revenue-106121)). The rate also drops when revenue does, so support weakens in the months it is most needed.
- **AUM and TVL are now 2.7x apart.** Maple reported $4.73B AUM and $4.4M of revenue for Q3 ([Maple](https://maple.finance/insights/maple-q3-ecosystem-update)). DefiLlama shows $1.78B on 29 December ([snapshot](../../data/snapshots/2026-12-29-defillama.csv)). Dates and scope both differ.
- **Lending shrank in the fall.** Loans were $1.67B at the end of September ([Alea](https://alearesearch.io/reports/benchmark/maple-q3-2026)), down 9% from Q2. syrupUSDC assets fell about 12% between 19 October and early November to $2.36B ([CryptoNews](https://cryptonews.net/news/altcoins/33729125/)). The Ethereum syrupUSDC pool contract holds $641M ([Appendix D](../appendix-d-onchain-proof.md)). We could not reconcile the two.
- **It keeps arriving early on new chains.** In H2 2026 syrupUSDC launched on Circle's Arc on the chain's first day, and Aave V4 there accepts it as collateral. A third token, syrupUSDG, went live on Ethereum, Robinhood Chain, Arbitrum, Ink and Solana ([Maple](https://maple.finance/insights/new-in-product-at-maple-q3-q4-2026)).

## What to learn from it (our view)

- Credit protocols sell underwriting, so an underwriting failure is a GTM catastrophe. Risk management is the growth strategy.
- An institution-first protocol can add retail distribution later via a wrapped product (Syrup). The mullet works in both directions.
- Buybacks funded by revenue are the credible version of "token value accrual," which makes them a retention tool. Maple is the clearest quantitative example in this set of the shift from points to revenue-backed incentives.
- A rules-based buyback is more credible than a promised percentage, because holders can predict it. It is also procyclical, so do not sell it as a floor.
