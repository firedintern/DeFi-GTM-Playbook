---
protocol: Aave
category: Lending
tvl_snapshot: "$13.9B (29 Dec 2026 DefiLlama; $12.8B on 10 July 2026, same method)"
gtm_archetype: Embedded B2B2C
main_channels: Wallets, fintechs, white-labels, institutions
incentive_style: Late liquidity mining; targeted Merit rewards
---

# Aave: From Failed P2P Startup to Embedded Yield Infrastructure

## Founding wedge

Aave started as ETHLend, a 2017 ICO ($16.2M raise) doing peer-to-peer crypto loans. Matching was slow and liquidity fragmented. By 2018 it had done only ~$3M in volume. The key GTM decision was the 2018–2020 pivot: rebrand to Aave and replace P2P matching with **pooled liquidity markets**. Lenders deposit into a pool, borrowers draw instantly. Mainnet launched January 2020 and hit $1B TVL by August 2020 (verified; widely documented).

## GTM & growth levers

- **Product innovation as marketing.** Flash loans, aTokens (interest-bearing receipts), and rate switching earned developer attention and press no ad budget could buy. They made Aave the protocol builders had to understand. That is category-level developer marketing, before any explicit B2B motion.
- **Token migration + safety brand.** The LEND to AAVE migration (100:1, Oct 2020) introduced the Safety Module: staked AAVE as a backstop. Safety became the brand, structurally rather than rhetorically.
- **Liquidity mining, late and deliberate (April 2021).** stkAAVE rewards coincided with Aave overtaking Compound as the #1 lending protocol; the causal link is plausible but not directly documented (inference). Aave was a fast follower on incentives. It spent to convert leadership, not to buy discovery. The modern successor is the **Merit program**: periodic merkle-based reward distributions targeting specific behaviors and markets, a surgical replacement for blanket emissions. Merit appears to have been retired in September 2026, though the only source found is a [third-party developer's note](https://github.com/0xPabloLI/aaveapy/pull/819).
- **Aggressive multichain expansion** (Polygon 2021 onward; 22 chains per DeFiLlama protocol data), capturing each new ecosystem's incentive programs as free customer acquisition.

```
Aave growth loop: innovation to embedded distribution

1. Product innovation (flash loans, aTokens, Safety Module)
        -> 2. Developer attention and integrations
        -> 3. Deep pooled liquidity, 22 chains
        -> 4. Embedded distribution (wallets, fintechs, white-labels)
        -> 5. Margin capture (GHO stablecoin, Horizon RWA)
        -> 6. Reinvest in incentives and integrations (Merit, ecosystem programs)
        -> loops back to 1

        5 also feeds -> Institutional track (2025-26): Horizon permissioned RWA,
                         Blockdaemon vaults, Kraken/Ink white-label
```

## Distribution channels

Aave's channel mix today:

- **Wallets and fintech apps**: "stablecoin earn" inside MetaMask, Bitget Wallet (80M reported users), LatAm fintechs (Lemon, Ripio, Belo, Buenbit), and commerce platforms like Whop. These users never see Aave's brand.
- **White-label deployments**: the DAO approved the Ink Foundation (Kraken-backed) white-label of Aave V3 ("Tydro") on Kraken's Ink L2, with revenue share back to the DAO (verified: The Block, Aave governance).
- **Institutional rails**: Blockdaemon made Aave Vaults the exclusive DeFi yield provider in its Earn Stack (verified: joint announcement), and J.P. Morgan's Kinexys (then Onyx) used a modified permissioned Aave in the 2022 MAS Project Guardian pilot. That one is older and narrower than sometimes reported, but it is real institutional signaling.
- **Its own front end and app**, backed by a MiCAR CASP license in Ireland for zero-fee fiat ramps.

The strategic read: Aave is competing to become the default credit substrate for third-party interfaces, not a destination app.

## Current phase (2025–2026)

2025 was Aave's best year (per Aave's 2025 Year in Review): peak deposits of $75B, ending the year at $55B. TVL stands at $23.3B on the July 2026 leaderboard view (time-sensitive; deposit and TVL methodologies differ). GHO, the native stablecoin (~$600M supply at snapshot), changes the economics of distribution: one GHO minted earns the DAO roughly what $10 of borrow does, and sGHO savings (4.25% APR) holds roughly a quarter of supply (~$148M) as sticky deposits. Owning the monetary asset lets Aave fund incentives and retention from margin instead of treasury.

Horizon (Aug 2025, with VanEck, Circle, Ripple, WisdomTree, Securitize and others) pairs permissioned RWA collateral with permissionless stablecoin supply: $570M+ deposits at end-2025 (see the December update for a lower TVL reading). Read Horizon as a permissioned-wrapper GTM move: the point is unlocking institutional allocation channels, not adding asset types. V4 (live on Ethereum since 30 March 2026) makes GHO the settlement asset of a hub-and-spoke architecture.

## Update: December 2026

Where this section and the text above disagree, this section is newer. How each source was checked: [Appendix E](../appendix-e-claim-audit.md).

- **The KelpDAO exploit is the biggest omission in the July edition.** On 18 April 2026 an attacker drained 116,500 rsETH (~$292M) from Kelp's LayerZero bridge with a forged message and borrowed real assets against it on Aave ([The Block](https://www.theblock.co/post/398204/kelp-dao-shifts-blame-layerzero)). Aave's own contracts were not reported as broken. The collateral it had listed was. Aave's first report modeled $123.7M or $230.1M of bad debt, depending on how Kelp shared the loss (The Block).
- **The debt is still being cleared.** On 26 December 2026 the DAO passed Proposal 565, committing up to 39,639 ETH (~$63M) from its treasury. Reported remaining shortfall: 52,964 WETH on Ethereum Core and about 29,835 WETH on Arbitrum. The approved amount covers about 75% of the Ethereum gap and nothing on Arbitrum. The spend would leave roughly $31M in the treasury, by one delegate's estimate ([Forklog](https://forklog.com/en/aave-dao-approves-up-to-63m-to-cover-debts-after-kelp-hack/), [Forex Crunch](https://www.forexcrunch.com/blog/2026/12/29/aave-dao-39639-eth-kelp-exploit-bad-debt/)). The Ethereum figure is confirmed on-chain: the pool itself records a deficit of 52,964 WETH ([Appendix D](../appendix-d-onchain-proof.md)).
- **Almost half of TVL was gone in a week.** It went from $26.4B on 18 April to $14.3B on 24 April. It has been roughly flat since July: $12.8B on 10 July, $13.9B now ([TVL history](../../data/snapshots/2026-12-29-tvl-history.csv)).
- **The $23.3B in the July edition was not TVL.** On 10 July DefiLlama showed $12.8B of TVL and $10.3B borrowed. The published figure matches the two added together.
- **Three core contributors left in one spring.** BGD Labs announced its exit in February, the Aave Chan Initiative in March ([The Block](https://www.theblock.co/news/defi/2026-03-03-aave-chan-initiative-marc-zeller-leave-governance-tensions-391872)), and risk manager Chaos Labs in April ([Tiger Research](https://reports.tiger-research.com/p/is-chaos-labs-exit-the-privatization-eng)).
- **"Aave Will Win" passed in April.** The framework sends all revenue from Aave-branded products to the DAO treasury. In return, the first binding vote gave Aave Labs $25M in stablecoins and 75,000 AAVE ([The Block](https://www.theblock.co/news/ecosystems/2026-04-12-aave-dao-approves-25-million-aave-labs-funding-grant-in-binding-aave-will-win-vote-397138)). Buybacks were reported paused from 19 April. Whether they have resumed is unconfirmed.
- **V4 went live on Ethereum on 30 March 2026** ([The Block](https://www.theblock.co/news/defi/2026-03-30-aave-v4-launches-ethereum-mainnet-395617)). It holds $1.03B against V3's $12.7B ([snapshot](../../data/snapshots/2026-12-29-defillama.csv)).
- **GHO supply depends on what you count.** 710M GHO exist on Ethereum ([Appendix D](../appendix-d-onchain-proof.md)), while DefiLlama counts about 267M as circulating. Quote the basis with the number.
- **Horizon looks smaller than its headlines.** Aave reported $570M+ in deposits at end-2025 ([Aave](https://aave.com/blog/aave-2025-recap)). DefiLlama counts $212M of TVL on 29 December 2026, down from a $421M peak in January ([DefiLlama](https://api.llama.fi/protocol/aave-horizon-rwa)). Deposits and TVL net out borrows differently, so do not read this as a straight decline.

## GTM lessons (inference)

- Kill a failing model fast. The pivot, not the ICO, created the company.
- In financial products, safety is a brand. Invest in it structurally (Safety Module), not rhetorically.
- Grow margin by owning the money leg (GHO) once you own the flow.
- The largest growth channel in 2025–2026 DeFi is other people's front ends.
- Listing collateral is a partnership, and you inherit the partner's weakest link. Aave's safety brand took its worst hit from someone else's bridge configuration.
