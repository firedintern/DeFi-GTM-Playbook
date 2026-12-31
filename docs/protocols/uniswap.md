---
protocol: Uniswap
category: DEX
tvl_snapshot: "$2.6B (29 Dec 2026 DefiLlama; $3.0B on 10 July 2026, same method)"
gtm_archetype: Platform for developers
main_channels: Aggregators, API, hooks, own chain/L2
incentive_style: One retroactive airdrop; grants
---

# Uniswap: Simple enough to become the default, defended with an airdrop

## The problem it solved first

Launched November 2018 by Hayden Adams on an Ethereum Foundation grant, Uniswap's AMM replaced order books with a constant-product formula anyone could LP into. What decided it was **permissionless listing**: every new token could create its own market instantly, so every token launch in the 2020 DeFi summer marketed Uniswap. TVL grew from about $27M to $2.2B during 2020, roughly 80 times ([DefiLlama history](../../data/snapshots/2026-12-29-history-checks.csv)).

## How it grew

- **No token, until attacked.** SushiSwap's August 2020 vampire attack forked the code and used emissions to pull liquidity away. The threat first swelled Uniswap's own TVL, to nearly $2B, as farmers staked its LP tokens. The migration then cut it from $1.58B to $0.53B in one day, 9 to 10 September ([DefiLlama history](../../data/snapshots/2026-12-29-history-checks.csv)). SushiSwap walked away with about $810M ([Gemini](https://www.gemini.com/cryptopedia/sushiswap-uniswap-vampire-attack)). Uniswap's response, the **UNI airdrop of September 16, 2020** (400 UNI to each of 251,534 past user addresses, [Uniswap](https://blog.uniswap.org/uni)), is arguably the most consequential GTM act in DeFi history. It rewarded past loyalty instead of bribing future users, and the rest of the industry copied the format. TVL passed its pre-migration high within four days, at $2.1B on 20 September ([DefiLlama history](../../data/snapshots/2026-12-29-history-checks.csv)). UNI liquidity mining started that week too, so the airdrop does not get all the credit.
- **Out-innovate the forks**: V3's concentrated liquidity shipped under a Business Source License. For as long as the license ran, competitors could not simply copy the code.
- **Developers first**: thanks to open source code, SDKs, grants, and Foundation builder programs, thousands of external teams extend the protocol. Uniswap still runs no heavy ongoing emissions.

## Where its users come from

Volume comes from aggregators and wallets (1inch and others), integrators using the API, the mobile wallet, UniswapX (intent-based routing), and Unichain, its own L2.

V4 (January 2025) shifts the focus to developers. Hooks make pools programmable, and two programs promote them. The Foundation's Hook Design Lab gives hook teams such as Bunni and Euler technical, GTM and incentive support ([Uniswap Foundation](https://uniswapfoundation.org/blog/ecosystem-update-sept-2025)). A separate DAO-endorsed Growth Program, run by AlphaGrowth, offers co-marketing ([forum](https://gov.uniswap.org/t/rfc-call-to-ecosystem/25209)). Uniswap used to rely on network effects. Now it is **actively building an ecosystem**, moving from "the default DEX" to "the programmable liquidity layer," and from acquiring users to supporting developers. The UNIfication proposal (passed December 2025) activated fees and a UNI burn, so Uniswap began charging for its default status after seven years of free growth. Spot volume was $49.4B in the 30 days to 29 December 2026, about $1.6B a day, and $4.1T all-time ([DefiLlama](https://api.llama.fi/summary/dexs/uniswap)).

## Update: December 2026

Where the two disagree, trust this section over the text above. [Appendix E](../appendix-e-claim-audit.md) shows how each source was checked.

- **UNIfication passed and executed in December 2025.** The July edition still called it a proposal. It turned on protocol fees and burned 100M UNI from the treasury. The burn went through at about 4:30 UTC on 28 December 2025. The forum post gives 29 December for execution ([governance](https://gov.uniswap.org/t/unification-proposal/25881), [Cointelegraph](https://cointelegraph.com/news/uniswap-executes-100m-uni-burn-after-fee-switch-approval)).
- **How it works:** fees collect in a contract called TokenJar and can leave only when someone burns UNI through Firepit ([contracts](https://github.com/Uniswap/protocol-fees#ethereum-mainnet-chain-id-1)). Onchain, 116.4M UNI sits at the burn address, so about 16.4M has been burned on top of the one-time 100M ([Appendix D](../appendix-d-onchain-proof.md)).
- **It earns real money now.** DefiLlama tracks $6.3M of protocol revenue in the past 30 days, mostly from V3 ([snapshot](../../data/snapshots/2026-12-29-defillama.csv)).
- **Fees expanded in stages**: eight more networks in February 2026 and many V4 pools in July, per secondary coverage. No official post was found, though the V4 fee contracts are listed in the repo above.
- **V4 is close to V3.** V4 holds $0.92B and V3 $1.13B ([snapshot](../../data/snapshots/2026-12-29-defillama.csv)).
- **The app became a place to launch and list assets.** Since June 2026 any team can set up a token auction in the web app. Aztec raised $59M from over 17,000 bidders with the same auction contracts in November 2025 ([Uniswap Labs](https://www.aol.com/articles/uniswap-labs-launches-auction-creation-192900000.html)). 430+ of Ondo's tokenized stocks and ETFs were live in Uniswap's apps by July ([Uniswap Labs](https://uniswap.substack.com/p/building-with-rwas)).

## What to learn from it (our view)

- If anyone can list without permission, your users do your BD for you.
- Rewarding past use beats bribing future users. It picks out real users and creates lasting goodwill.
- Beat forks by shipping faster and licensing your code, and start charging only once nobody can take your default status.
