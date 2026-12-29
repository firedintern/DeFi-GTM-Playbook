---
protocol: Uniswap
category: DEX
tvl_snapshot: "$2.6B (29 Dec 2026 DefiLlama; $3.0B on 10 July 2026, same method)"
gtm_archetype: Developer platform
main_channels: Aggregators, API, hooks, own chain/L2
incentive_style: One retroactive airdrop; grants
---

# Uniswap: Default Status Through Simplicity, Defended by Airdrop

## Founding wedge

Launched November 2018 by Hayden Adams on an Ethereum Foundation grant, Uniswap's AMM replaced order books with a constant-product formula anyone could LP into, and, decisively, **permissionless listing**: every new token could create its own market instantly. That single property made every token launch in the 2020 DeFi summer an act of Uniswap marketing. TVL grew from about $27M to $2.2B during 2020, roughly 80 times ([DefiLlama history](../../data/snapshots/2026-12-29-history-checks.csv)). Supply-side onboarding became marketing itself.

## GTM & growth levers

- **No token, until attacked.** SushiSwap's August 2020 vampire attack forked the code and used emissions to pull liquidity away. The threat first swelled Uniswap's own TVL, to nearly $2B, as farmers staked its LP tokens. The migration then cut it from $1.58B to $0.53B in one day, 9 to 10 September ([DefiLlama history](../../data/snapshots/2026-12-29-history-checks.csv)). SushiSwap walked away with about $810M ([Gemini](https://www.gemini.com/cryptopedia/sushiswap-uniswap-vampire-attack)). Uniswap's response, the **UNI airdrop of September 16, 2020** (400 UNI to each of 251,534 past user addresses, [Uniswap](https://blog.uniswap.org/uni)), is arguably the most consequential GTM act in DeFi history. It rewarded loyalty retroactively rather than bribing prospectively, and set the industry's retroactive-airdrop template. TVL passed its pre-migration high within four days, at $2.1B on 20 September ([DefiLlama history](../../data/snapshots/2026-12-29-history-checks.csv)). UNI liquidity mining started that week too, so the airdrop does not get all the credit.
- **Out-innovate the forks**: V3's concentrated liquidity shipped under a Business Source License, converting code from a liability into a time-locked moat.
- **Developer-first ecosystem**: open source, SDKs, grants, and Foundation builder programs mean thousands of external teams extend the protocol. Uniswap still runs no heavy ongoing emissions.

## Distribution channels

Aggregators and wallets routing volume (1inch and others), integrators via the API, the mobile wallet and UniswapX (intent-based routing), and Unichain, its own L2.

V4 (January 2025) reframes GTM around developers: hooks turn pools into programmable infrastructure, and two programs push it. The Foundation's Hook Design Lab gives hook teams such as Bunni and Euler technical, GTM and incentive support ([Uniswap Foundation](https://uniswapfoundation.org/blog/ecosystem-update-sept-2025)). A separate DAO-endorsed Growth Program, run by AlphaGrowth, offers co-marketing ([forum](https://gov.uniswap.org/t/rfc-call-to-ecosystem/25209)). This is the shift from passive network effects to **active ecosystem orchestration**: from "the default DEX" to "the programmable liquidity layer," which changes the GTM model from user acquisition to ecosystem design. The UNIfication proposal (passed December 2025) activated fees and a UNI burn, monetizing default status after seven years of free growth. Spot volume was $49.4B in the 30 days to 29 December 2026, about $1.6B a day, and $4.1T all-time ([DefiLlama](https://api.llama.fi/summary/dexs/uniswap)).

## Update: December 2026

Where this section and the text above disagree, this section is newer. How each source was checked: [Appendix E](../appendix-e-claim-audit.md).

- **UNIfication passed and executed in December 2025.** The July edition still called it a proposal. It turned on protocol fees and burned 100M UNI from the treasury. The burn went through at about 4:30 UTC on 28 December 2025. The forum post gives 29 December for execution ([governance](https://gov.uniswap.org/t/unification-proposal/25881), [Cointelegraph](https://cointelegraph.com/news/uniswap-executes-100m-uni-burn-after-fee-switch-approval)).
- **How it works:** fees collect in a contract called TokenJar and can leave only when someone burns UNI through Firepit ([contracts](https://github.com/Uniswap/protocol-fees#ethereum-mainnet-chain-id-1)). On-chain, 116.4M UNI sits at the burn address, so about 16.4M has been burned on top of the one-time 100M ([Appendix D](../appendix-d-onchain-proof.md)).
- **It earns real money now.** DefiLlama tracks $6.3M of protocol revenue in the past 30 days, mostly from V3 ([snapshot](../../data/snapshots/2026-12-29-defillama.csv)).
- **Fees expanded in stages**: eight more networks in February 2026 and many V4 pools in July, per secondary coverage. No official post was found, though the V4 fee contracts are listed in the repo above.
- **V4 is close to V3.** V4 holds $0.92B and V3 $1.13B ([snapshot](../../data/snapshots/2026-12-29-defillama.csv)).

## GTM lessons (inference)

- Permissionless supply-side onboarding makes your users your BD team.
- Retroactive rewards beat prospective bribes. They select for real users and create lasting goodwill.
- Win fork wars with shipping velocity plus licensing, then monetize only after default status is unassailable.
