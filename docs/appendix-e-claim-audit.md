# Appendix E: Claim Audit, December 2026

What was wrong, missing or out of date in the July 2026 edition (v13), and what replaced it. The evidence links sit next to each claim in the linked case studies.

## How this pass was done, and its limits

**Most web sources were not opened.** The research environment blocked direct access to news sites, protocol blogs and governance forums, so those claims rest on search-engine extracts of the linked pages. A wrong date or missing qualifier could have slipped through. Opening a link and confirming it is the most useful thing a contributor can do.

| Label | Meaning |
|---|---|
| **On-chain** | Read from a contract at a stated block. See [Appendix D](appendix-d-onchain-proof.md) |
| **Data** | Taken from a saved dataset in [data/](../data/) |
| **Opened** | Someone read the linked page and it supports the claim |
| **Search** | Only a search extract of the page was read |
| **Unchecked** | Carried over from an earlier edition |

Anything not listed here or in a December update is **Unchecked**. That includes older claims the text calls "verified".

## Corrections

| Where | July 2026 claim | Problem | Now | Evidence |
|---|---|---|---|---|
| Aave | No mention of the April 2026 KelpDAO exploit or Aave's bad debt | Missing | Added, with the December treasury vote | Search |
| Aave, Morpho, Maple | July TVL of $23.3B, $10.8B and $4.1B | Wrong basis | Aave's figure included borrowed funds; the others appear to. Restated as $12.8B, $7.0B and $2.0B on 10 July | Data |
| Market | DeFi TVL was $130-180B in July 2026 | Wrong | $71.5B in mid-July on DefiLlama's daily series | Data |
| Aave | V4 was "approved March 2026" | Outdated | Live on Ethereum since 30 March 2026 | Search |
| Aave | Merit is the current incentive program | Outdated | Reported retired September 2026, on one developer's note | Search, weak |
| EigenCloud | a16z's $100M backed the narrative "before a single deposit" | Wrong | The raise was February 2024. Deposits opened in June 2023 | Search |
| EigenCloud | The cloud platform is the successful second act | Outdated | EigenDA is being wound down; EigenVerify is closed | Search |
| Ethena | Converge is an L1 hedging Ethena's cyclicality | Wrong | It never launched | Search |
| Maple | About 25% of revenue goes to buybacks | Outdated | 10%, 20% or 30% by revenue tier since July 2026 | Search |
| Morpho | Coinbase's use of Midnight is unconfirmed | Outdated | Live since 22 September 2026 | Search |
| Ondo | No mention of the founder's death or control dispute | Missing | Added, with the December ruling | Search |
| Ondo | OUSG holds $1.1B+ | Outdated | $316M on 1 December 2026 | Search |
| Pendle | A 30-day uptick may signal recovery | Outdated | TVL fell another 54% from 10 July | Data |
| Sky | The migration "completed in April 2026" and was the largest in crypto history | Unsupported | Exchanges converted from April to May. The superlative traces to one blog | Search |
| Curve | crvUSD supply cannot be verified (~$120M to $2B+) | Resolved | 2.02B minted, about 188M circulating. Sources mixed the two | On-chain, Data |
| Uniswap | UNIfication is a proposal, after "eight years" of free growth | Wrong | Passed December 2025, seven years after launch | Search |
| ether.fi | Card volume is $0.65-2M a day | Outdated | About $5M a day in November 2026 | Search |
| Synthesis | veBAL ended with a "November 2025 exploit-driven shutdown" | Wrong | The exploit was November 2025. The Labs shutdown was March 2026 | Search |
| Website | Live benchmark for Lido, Pendle and ether.fi | Broken | DefiLlama renamed or recategorized them. Lookups fixed | Data |
| Website | Live benchmark called Ondo "below the median" | Broken | DefiLlama no longer returns a TVL for it. The page now says so | Data |

## Confirmed

| Where | Claim | Evidence |
|---|---|---|
| Aave | 52,964 WETH of bad debt remains on Ethereum Core | On-chain |
| Morpho | No protocol fee can be collected on Morpho Blue: the fee recipient is unset | On-chain |
| Uniswap | More than 100M UNI has been burned (116.4M) | On-chain |
| Curve | Convex controls about half of veCRV (54.9%) | On-chain |
| Curve | TVL peaked at $24.3B on 5 January 2022 | Data |
| Pendle | TVL peaked at $13.39B on 19 September 2025, and at $6.7B in June 2024 | Data |
| EigenCloud | The points-era peak was $20.1B, on 6 June 2024 | Data |
| Morpho | $175M raise in June 2026, co-led by Paradigm, a16z crypto and Ribbit, at up to $2B | Search |
| Pendle | sPENDLE replaced vePENDLE in January 2026 | Search |
| Lido | LDO launched with a 0.4% airdrop to early stakers | Search |

## Still open

| Where | Question |
|---|---|
| Aave | Have AAVE buybacks resumed since the April pause? |
| Aave | Is there an official Merit retirement post? |
| Lido | Is there any primary source for 15 LDO per referred staker? None was found |
| EigenCloud | Did the Protocol Council approve ELIP-21? |
| Sky | How much of Keel's $500M was actually deployed? |
| Maple | Why does the syrupUSDC contract show $641M when coverage says $2.36B? |
| Sky | Why does Sky report $9.70B USDS at Q3 when DefiLlama shows $6.67B? |
| Lido | Did the December 2026 vote on the 2027 plan pass? |
| Balancer | Did the September 2026 proposal to wind down the protocol pass? |

**Watch for circular sources.** One search for Lido's early incentives returned this repository as the evidence. If a page cites this playbook, or repeats its wording, it does not count as a source.
