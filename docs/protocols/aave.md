---
protocol: Aave
category: Lending
tvl_snapshot: "$13.9B (29 Dec 2026 DefiLlama; $12.8B on 10 July 2026, same method)"
gtm_archetype: Built into other apps
main_channels: Wallets, fintechs, white-labels, institutions
incentive_style: Late liquidity mining; targeted Merit rewards
---

# Aave: From failed P2P startup to the lending behind other apps

## The problem it solved first

Aave started as ETHLend, a peer-to-peer crypto lender that raised $16.2M in a November 2017 ICO and rebranded in September 2018 ([Staking Rewards](https://www.stakingrewards.com/savings/aave)). Matching lenders and borrowers one by one was slow and split up liquidity. The decision that mattered was to replace it with **pooled liquidity markets**, where lenders deposit into a pool and borrowers draw from it instantly. The pooled version launched in early 2020 and passed $1B TVL on 16 August 2020 ([DefiLlama history](../../data/snapshots/2026-12-29-history-checks.csv)).

## How it grew

- **Product innovation as marketing.** Flash loans, aTokens (interest-bearing receipts), and rate switching earned developer attention and press that no ad budget could buy. Builders had to understand Aave, so it was marketing to developers before it had any explicit B2B motion.
- **A new token and a safety fund.** The LEND to AAVE migration (100:1, [Aave](https://raw.githubusercontent.com/aave/aavenomics/master/README.md), live on 2 October 2020, [Glassnode](https://research.glassnode.com/aave-token-analysis-migration-staking/)) introduced the Safety Module: staked AAVE as a backstop. The safety brand had real money behind it.
- **Liquidity mining, started late on purpose (April 2021).** Governance switched on 2,200 stkAAVE a day on 26 April 2021 ([proposal 11](https://governance-v2.aave.com/governance/proposal/11/)). Aave's TVL first passed Compound's again a week later, on 3 May, and stayed ahead for the rest of the year from 13 May ([DefiLlama history](../../data/snapshots/2026-12-29-history-checks.csv)). The timing fits; that the rewards caused it is inference. Aave copied incentives quickly, and spent them on taking the lead because people already knew it. The later version is the **Merit program**: periodic merkle-based rewards for specific behaviors and markets, in place of blanket emissions. Merit appears to have been retired in September 2026, though the only source found is a [third-party developer's note](https://github.com/0xPabloLI/aaveapy/pull/819).
- **Aggressive multichain expansion** (Polygon 2021 onward; 23 chains on [DefiLlama](https://api.llama.fi/protocol/aave), 29 December 2026). Each new ecosystem's incentive program brought in customers for free.

```
Aave growth loop: innovation to embedded distribution

1. Product innovation (flash loans, aTokens, Safety Module)
        -> 2. Developer attention and integrations
        -> 3. Deep pooled liquidity, 23 chains
        -> 4. Embedded distribution (wallets, fintechs, white-labels)
        -> 5. Margin capture (GHO stablecoin, Horizon RWA)
        -> 6. Reinvest in incentives and integrations (Merit, ecosystem programs)
        -> loops back to 1

        5 also feeds -> Institutional track (2025-26): Horizon permissioned RWA,
                         Blockdaemon vaults, Kraken/Ink white-label
```

## Where its users come from

Aave reaches users through:

- **Wallets and fintech apps**: "stablecoin earn" inside [MetaMask](https://aave.com/blog/aave-powers-metamask-stablecoin-earn) and [Bitget Wallet](https://finance.yahoo.com/news/bitget-wallet-aave-launch-stablecoin-113154082.html), four Latin American fintechs ([Lemon, Ripio, Belo and Buenbit](https://aave.com/blog/aave-latam-stablecoin-revolution)), and commerce platforms like [Whop](https://aave.com/blog/whop-aave-treasury). These users rarely see Aave's brand.
- **White-label deployments**: in July 2025 the DAO approved a white-label of Aave V3 for the Kraken-backed Ink Foundation. The DAO's share is worth at least a 5% reserve factor on borrow volume ([The Block](https://www.theblock.co/post/363538/aave-ink-foundation-white-label-version)). It launched as Tydro in October 2025 and peaked at $850M in deposits ([Aave](https://aave.com/blog/kraken-ink)).
- **Access for institutions**: Blockdaemon named Aave its "exclusive preferred provider" in 2025 ([Aave](https://aave.com/blog/blockdaemon)), then added 50+ Gauntlet-run vaults, including Morpho vaults, in March 2026 ([Gauntlet](https://www.gauntlet.xyz/resources/blockdaemon-integrates-50-gauntlet-vaults-for-institutional-access-to-onchain-yield)). So it is not exclusive today. J.P. Morgan's Kinexys (then Onyx) used a modified, permissioned Aave Arc in the 2022 MAS Project Guardian pilot ([Aave](https://aave.com/blog/kinexys-jpmorgan)). The pilot is older and narrower than sometimes reported, but it did signal institutional interest.
- **Its own front end and app**, backed by a MiCAR license in Ireland that covers only its zero-fee stablecoin ramps ([Aave](https://aave.com/blog/aave-micar-approval), November 2025).

Aave is competing to be the default lending layer behind other companies' interfaces, not a destination app.

## Where it stood by mid-2026

2025 was Aave's best year: deposits peaked at $75B and ended the year at $55B ([Aave](https://aave.com/blog/aave-2025-recap)). Deposits count borrowed funds; TVL does not, and it ended 2025 at $30.5B ([DefiLlama history](../../data/snapshots/2026-12-29-history-checks.csv)). GHO, the native stablecoin, changes the economics of distribution: Aave keeps the interest on GHO loans instead of a slice of it, and sGHO savings holds part of the supply as sticky deposits. That lets Aave pay for incentives and retention out of margin instead of its treasury.

Horizon (August 2025, with VanEck, Circle, Ripple, WisdomTree, Securitize and others, [Aave](https://aave.com/blog/horizon-launch)) pairs permissioned RWA collateral with permissionless stablecoin supply. Its size is in the December update. Horizon matters more for opening a channel to institutional money than for the asset types it adds. V4 (live on Ethereum since 30 March 2026) makes GHO the settlement asset of a hub-and-spoke architecture.

## Update: December 2026

Where the two disagree, trust this section over the text above. [Appendix E](../appendix-e-claim-audit.md) shows how each source was checked.

- **The KelpDAO exploit is the biggest omission in the July edition.** On 18 April 2026 an attacker drained 116,500 rsETH (~$292M) from Kelp's LayerZero bridge with a forged message and borrowed real assets against it on Aave ([The Block](https://www.theblock.co/post/398204/kelp-dao-shifts-blame-layerzero)). No report said Aave's own contracts were broken. The failure was in collateral it had listed. Aave's first report modeled $123.7M or $230.1M of bad debt, depending on how Kelp shared the loss (The Block).
- **The debt is still being cleared.** On 26 December 2026 the DAO passed Proposal 565, committing up to 39,639 ETH (~$63M) from its treasury. Reported remaining shortfall: 52,964 WETH on Ethereum Core and about 29,835 WETH on Arbitrum. The approved amount covers about 75% of the Ethereum gap and nothing on Arbitrum. The spend would leave roughly $31M in the treasury, by one delegate's estimate ([Forklog](https://forklog.com/en/aave-dao-approves-up-to-63m-to-cover-debts-after-kelp-hack/), [Forex Crunch](https://www.forexcrunch.com/blog/2026/12/29/aave-dao-39639-eth-kelp-exploit-bad-debt/)). The Ethereum figure is confirmed onchain: the pool itself records a deficit of 52,964 WETH ([Appendix D](../appendix-d-onchain-proof.md)).
- **Almost half of TVL was gone in a week.** It went from $26.4B on 18 April to $14.3B on 24 April. It has been roughly flat since July: $12.8B on 10 July, $13.9B now ([TVL history](../../data/snapshots/2026-12-29-tvl-history.csv)).
- **The $23.3B in the July edition was not TVL.** On 10 July DefiLlama showed $12.8B of TVL and $10.3B borrowed. The published figure matches the two added together.
- **Three core contributors left in one spring.** BGD Labs announced its exit in February, the Aave Chan Initiative in March ([The Block](https://www.theblock.co/news/defi/2026-03-03-aave-chan-initiative-marc-zeller-leave-governance-tensions-391872)), and risk manager Chaos Labs in April ([Tiger Research](https://reports.tiger-research.com/p/is-chaos-labs-exit-the-privatization-eng)).
- **"Aave Will Win" passed in April.** The framework sends all revenue from Aave-branded products to the DAO treasury. In return, the first binding vote gave Aave Labs $25M in stablecoins and 75,000 AAVE ([The Block](https://www.theblock.co/news/ecosystems/2026-04-12-aave-dao-approves-25-million-aave-labs-funding-grant-in-binding-aave-will-win-vote-397138)). Buybacks have been paused since 19 April, after the Kelp exploit, with no end date set ([governance forum](https://governance.aave.com/t/arfc-pause-aave-buybacks/24686)). A tracker shows none since that day ([tokenbuybacks.app](https://tokenbuybacks.app/), read 30 December). Some outlets reported a restart in June, but no governance record or tracker data was found to support it.
- **V4 went live on Ethereum on 30 March 2026** ([The Block](https://www.theblock.co/news/defi/2026-03-30-aave-v4-launches-ethereum-mainnet-395617)). It holds $1.03B against V3's $12.7B ([snapshot](../../data/snapshots/2026-12-29-defillama.csv)).
- **Aave now has a consumer app.** Aave Labs opened its savings app to everyone on 25 November 2026, after early access drew over $63M in under three months. New users get a variable 6% base rate for 90 days on up to $100,000, so retention will show only once those offers end ([News For Agent](https://newsforagent.com/news/2026-11-25/aave-labs-savings-app-launch)). ether.fi's app also borrows through Aave ([The Block](https://www.theblock.co/news/defi/2026-08-13-ether-fi-adds-tokenized-stocks-metals-and-aave-powered-portfolio-loans-in-latest-neobank-expansion-411704)).
- **GHO supply depends on what you count.** 710M GHO exist on Ethereum ([Appendix D](../appendix-d-onchain-proof.md)), while DefiLlama counts about 267M as circulating. Quote the basis with the number.
- **Horizon looks smaller than its headlines.** Aave reported $570M+ in deposits at end-2025 ([Aave](https://aave.com/blog/aave-2025-recap)). DefiLlama counts $212M of TVL on 29 December 2026, down from a $421M peak in January ([DefiLlama](https://api.llama.fi/protocol/aave-horizon-rwa)). Deposits and TVL net out borrows differently, so do not read this as a straight decline.

## What to learn from it (our view)

- Kill a failing model fast. The pivot created the company, not the ICO.
- In financial products, safety is a brand. Back it with something real, like the Safety Module.
- Once you own the flow, issue the money too (GHO) and keep more of the margin.
- The largest growth channel in 2025-2026 DeFi is other people's front ends.
- Listing collateral is a partnership, and you inherit the partner's weakest link. Aave's safety brand took its worst hit from someone else's bridge configuration.
