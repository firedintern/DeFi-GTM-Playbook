# Appendix E: Claim audit, December 2026

What was wrong, missing or out of date in the July 2026 edition (v13), and what replaced it. The evidence links sit next to each claim in the linked case studies.

## How this pass was done, and its limits

**The first pass could not open most web sources.** Those claims rested on search-engine extracts. Two later passes on 29 December opened every source linked from a December update that would load, and [found 13 errors or unsupported claims](#errors-found-by-opening-the-sources). Where a page refused automated visits, the link was swapped for one that opened, or the claim was narrowed.

**A maintainer opened the last two links in the December updates by hand on 30 December**, because the sites refuse automated visits. They confirmed that Pendle's Q4 fees fell about 17% (BeInCrypto) and that Spark reported $6.4B in Savings TVL at end-May (Crypto Briefing). Pendle's buybacks at about 7x emissions still rests on search extracts, which agree with each other. Links added to the older text have [their own list](#older-claims-checked-in-the-final-review).

| Label | Meaning |
|---|---|
| **Onchain** | Read from a contract at a stated block. See [Appendix D](appendix-d-onchain-proof.md) |
| **Data** | Taken from a saved dataset in [data/](../data/) |
| **Opened** | Someone read the linked page and it supports the claim |
| **Search** | Only a search extract of the page was read |
| **Unchecked** | Carried over from an earlier edition |

A claim with no link beside it and no row here is **Unchecked**. The [final review](#older-claims-checked-in-the-final-review) linked or removed the older data claims it could, and all of its links have been opened.

## Corrections

| Where | July 2026 claim | Problem | Now | Evidence |
|---|---|---|---|---|
| Aave | No mention of the April 2026 KelpDAO exploit or Aave's bad debt | Missing | Added, with the December treasury vote | Opened |
| Aave, Morpho, Maple | July TVL of $23.3B, $10.8B and $4.1B | Wrong basis | Aave's figure included borrowed funds; the others appear to. Restated as $12.8B, $7.0B and $2.0B on 10 July | Data |
| Market | DeFi TVL was $130-180B in July 2026 | Wrong | $71.5B in mid-July on DefiLlama's daily series | Data |
| Aave | V4 was "approved March 2026" | Outdated | Live on Ethereum since 30 March 2026 | Opened |
| Aave | Merit is the current incentive program | Outdated | Reported retired September 2026, on one developer's note | Search, weak |
| EigenCloud | a16z's $100M backed the narrative "before a single deposit" | Wrong | The raise was February 2024. Deposits opened in June 2023 | Opened (raise), Search (deposits) |
| EigenCloud | The cloud platform is the successful second act | Outdated | EigenDA is being wound down; EigenVerify is closed | Opened |
| Ethena | Converge is an L1 hedging Ethena's cyclicality | Wrong | It never launched | Opened |
| Maple | About 25% of revenue goes to buybacks | Outdated | 10%, 20% or 30% by revenue tier since July 2026 | Opened |
| Morpho | Coinbase's use of Midnight is unconfirmed | Outdated | Live since 22 September 2026 | Opened |
| Ondo | No mention of the founder's death or control dispute | Missing | Added, with the December ruling | Opened |
| Ondo | OUSG holds $1.1B+ | Outdated | $316M on 1 December 2026 | Opened |
| Pendle | A 30-day uptick may signal recovery | Outdated | TVL fell another 54% from 10 July | Data |
| Sky | The migration "completed in April 2026" and was the largest in crypto history | Unsupported | Exchanges converted from April to May. The superlative traces to one blog | Opened (dates), Search (superlative) |
| Curve | crvUSD supply cannot be verified (~$120M to $2B+) | Resolved | 2.02B minted, about 188M circulating on DefiLlama. Sources mixed the two | Onchain, Data |
| Uniswap | UNIfication is a proposal, after "eight years" of free growth | Wrong | Passed December 2025, seven years after launch | Opened |
| ether.fi | Card volume is $0.65-2M a day | Outdated | About $5M a day in November 2026 | Opened |
| Synthesis | veBAL ended with a "November 2025 exploit-driven shutdown" | Wrong | The exploit was November 2025. The Labs shutdown was March 2026 | Opened |
| Website | Live benchmark for Lido, Pendle and ether.fi | Broken | DefiLlama renamed or recategorized them. Lookups fixed | Data |
| Website | Live benchmark called Ondo "below the median" | Broken | DefiLlama no longer returns a TVL for it. The page now says so | Data |
| Website | Shared result links | Broken | Links failed if the answer to "What are you building?" was "An entirely new primitive". Fixed | Tested |

## Errors found by opening the sources

These were in the first December draft, written from search extracts.

| Where | Draft said | The page says |
|---|---|---|
| Aave | Kelp's attacker minted unbacked rsETH, and bad-debt estimates were $177M to $236M | A forged message drained 116,500 rsETH from the bridge. Aave modeled $123.7M or $230.1M |
| Lido | stVaults had "a goal of 1M ETH by end-2026" | The target was 1.05M, and in May Lido called its 2026 targets no longer achievable |
| Ondo | "Most" of the stock TVL is a token that backs USDY | About $423M of a reported $1.39B |
| Ondo | Bitquery's $3.6B count was from around the start of December | End of 19 November |
| Pendle | About 20% of supply was engaged under vePENDLE | The cited page gives no such figure. Removed |
| Uniswap | The 100M UNI burn was on 27 December 2025 | Cointelegraph gives 28 December, 4:30 UTC. The forum gives 29 December for execution |
| ether.fi | The card "out-earns" staking | DefiLlama's card revenue is an estimate: spending times 1.38%, before cashback. BlockPinned found the card near breakeven after cashback. Also corrected in the synthesis, playbook and website |
| ether.fi | A tracker recorded a $10M+ day of card volume | The cited page gives no such figure. Removed |
| ether.fi | The February move covered $160M+ in TVL | The cited page gives no figure. Now $220M at the April launch, from Optimism |
| Curve | Curve's docs give 186M crvUSD, split 105M and 60M between two products | The pages give none of these. Removed, and DIA's $229M added |
| JustLend | Buybacks cost $118.15M over five rounds | Neither cited page gives a total cost. Removed |
| Sky | The flagged share of PSM volume was 0.03% | Sky did say 0.03%, but its risk adviser said under 0.06%, and $518M of $968B is 0.054% |
| Aave | A vote sent all Aave-branded revenue to the DAO | That is the framework. The binding April vote approved the funding for Aave Labs |

## Launches the first draft missed

The first December pass checked existing claims and numbers. It did not search each protocol for new products, so it missed launches. A reader spotted Ethena Pay on 30 December, although it was already a row in [our own snapshot](../data/snapshots/2026-12-29-defillama.csv). All 15 protocols were then searched for launches and deals.

| Where | Added |
|---|---|
| Ethena | Ethena Pay, the Wirex deal, Tether's planned investment |
| Aave | Aave App |
| Lido | Lido Lend, swaps, newer stVaults figure |
| Morpho | Robinhood Earn, vault access to Midnight |
| Spark, Sky | FX Layer, Grove's facility with Galaxy |
| EigenCloud | Darkbloom |
| Maple | syrupUSDC on Arc, syrupUSDG |
| JustLend | SBM V2, rebrand |
| Ondo | December memorandums in Asia, Uniswap listing |
| ether.fi | Stocks, metals and portfolio loans |
| Uniswap | Auctions, tokenized stocks |
| Curve | LlamaLend V2 |
| Pendle | Nothing new found beyond its Q4 update |
| Hyperliquid | HIP-4, HYPE ETFs |

**Opened:** every page linked for these items. Many are secondary coverage, because Ethena's blog showed no posts to an automated reader and several news sites refused. The terms of Tether's investment come from Ethena's post as quoted by CoinJournal. The search favored large English-language news, so smaller launches may still be missing.

The maintainer then researched seven open questions, and each answer was checked against a source. That settled three: Lido's 2027 votes passed, Aave's buybacks are still paused, and outside builders can launch HIP-4 markets with a 500,000 HYPE stake. An early report of 1,000,000 HYPE was out of date.

## Older claims, checked in the final review

The July text had almost no links. On 29 December each data claim in it was tested against DefiLlama's history, a primary source or news coverage, then linked, corrected or removed. The past values are saved in [history checks](../data/snapshots/2026-12-29-history-checks.csv), and `python3 scripts/check_history.py` rebuilds them.

**What was wrong**

| Where | July 2026 claim | What the source shows | Evidence |
|---|---|---|---|
| Sky | DAI plus USDS supply was flat through mid-2025, and DAI "resurged" | Partly right. Supply was flat in the second quarter and DAI did recover by August, but combined supply had jumped 54% in the first quarter, all from USDS | Data, Opened |
| Sky | USDS grew ~86% in 2026 | Up 53% from 1 January to the April peak. Now shown as supply on dates | Data |
| Spark | Over $170M of annualized revenue | $15.8M in 2025 | Data |
| Spark | Liquidity Layer peaked near $2.8B | $4.55B on 27 July 2025 | Data |
| Spark | "200K users" did not survive onchain scrutiny | The two counts measure different things. Reworded, also on the website | Opened |
| Uniswap | Liquidity grew ~15,000% in 2020 | About 80 times, from $27M to $2.2B | Data |
| Uniswap | SushiSwap took "billions", and daily volume passed $1B shortly after the airdrop | SushiSwap got about $810M. Volume stayed under $1B until 26 October 2020 | Opened, Data |
| Ethena | Shards ended when USDe reached $1B on 1 April 2024 | $1B came in mid-March. The campaign closed on 1 April | Data, Opened |
| Lido | 15 LDO per referred staker | 15 LDO per ETH staked, in the proposal | Opened |
| Lido | First Curve program was about 1M LDO | 5M LDO over a month | Opened |
| Aave | Blockdaemon uses Aave exclusively | True of the 2025 announcement. Morpho vaults were added in March 2026 | Opened |
| Curve | crvUSD is in "deep decline" from its peak, with a low near $23M | Peaked at $376M in December 2025, now $187M | Data |
| Curve | The deepest drawdown in the set | Pendle has fallen as far | Data |
| Morpho | Coinbase originated $2B+ | Coverage found supports $1B in 2025 and $1.4B outstanding in September 2026 | Opened |
| Maple | Revenue grew 50-150% a year | $2.8M in 2024 to $12.4M in 2025, about 4.4 times | Data |
| Synthesis | Balancer voted to phase out veBAL, and the wind-down was open | The wind-down vote passed in September 2026 | Opened |

**Removed, because no source was found:** ETHLend's ~$3M volume, Bitget's 80M users, GHO's $10-to-$1 economics and sGHO figures (Aave); a ~60% share of the exchange market (Ethena); "100+ AVSs" (EigenCloud); a 30-50M user target market and the $0.65-2M a day range (ether.fi); "30+ curators" providing Midnight's launch liquidity and a CEO quote (Morpho); a thin salesforce (Ondo); $2.5B earmarked and a 60% rise in Solana RWAs (Sky); Boros driving most onchain yield trading (Pendle); API speed and chain counts (Uniswap).

**Partner lists, sourced on 30 December:** Aave's wallets and fintechs, Morpho's partners and Ondo's custodians now link to announcements, mostly the protocols' own. Every linked page was opened. Fireblocks was removed from Ondo's custodians: its [Ondo page](https://www.fireblocks.com/?p=31446) covers wallet tools, not custody. Gemini, Kraken and World appear on Morpho's customer list with no detail. Morpho's post is unclear on whether Ledger Enterprise is live.

**Opened on 30 December**

Links that had only been read as search extracts were opened and compared with the text. Most backed the claim. These did not, and were fixed:

| Case study | What we said | What the page says |
|---|---|---|
| Spark | Four addresses hold about a third of sUSDS, and 2,824 retail wallets hold it directly | Four wallets hold 39%. No wallet count is given; retail holds 0.6% directly |
| Spark | 65% of SPK goes to Sky users by farming over 10 years | 65% went to the Sky ecosystem. 4.55B of the 10B supply is farmed over 10 years |
| Ethena | Shards ran about five weeks | About six weeks |
| Ethena | BUIDL is 90% of USDtb's reserves | Over 90%, as a plan at launch |
| ether.fi | Card opened to U.S. users in April 2025 | Reported on 1 May 2025, in select states at first |
| Curve | A two-week bribe round paid $15M in January 2022 | The source is gone. Replaced with a record $21M round in April 2022 |
| Morpho | Curators earn fees on the deposits they attract | They can charge fees, and some vaults charge none |
| Sky | Endgame is often blamed for slow adoption (Blockworks) | It calls adoption mixed but does not blame Endgame. Now marked as inference |

**Opened by a maintainer**

Ten pages refuse automated visits or were down, so a maintainer opened them by hand on 30 December. Nine backed the claim, and the Sky one is corrected above.

| Case study | Confirmed | Link |
|---|---|---|
| Aave | The LEND migration went live on 2 October 2020 | [Glassnode](https://research.glassnode.com/aave-token-analysis-migration-staking/) |
| Lido | SEC staff statement, August 2025 | [SEC](https://www.sec.gov/newsroom/press-releases/2025-104-securities-exchange-commission-division-corporation-finance-issues-staff-statement-certain-liquid) |
| Spark | Proposed $200M starting ceiling | [CoinDesk](https://www.coindesk.com/markets/2023/02/08/makerdao-contributors-propose-first-native-liquidity-market-focused-on-dai-stablecoin/) |
| Ethena | Shards ended on 1 April 2024, and was set to end at three months or $1B | [CoinGecko](https://www.coingecko.com/learn/ethena-labs-airdrop-shard-campaign) |
| Maple | MIP-019 passed with over 99% in favor, closing 31 October 2025 | [Vote](https://gl.app/dao/maple.eth/proposals/0x8151eb49b56770b882e8d9b6affd4a698572fc6eec31001c74bd977f61c84374) |
| JustLend | Launch on 7 December 2020 | [DappRadar](https://dappradar.com/blog/tron-launches-defi-lending-platform-justlend) |
| JustLend | sTRX and energy rental, April 2023 | [Press release](https://cryptoslate.com/press-releases/defi-platform-justlend-dao-unveils-staked-trx-and-energy-rental-features/) |
| Synthesis | Jupiter bought Rain.fi | [Crypto Briefing](https://cryptobriefing.com/jupiter-credit-market-acquisition) |
| Synthesis | BIP-919 passed in April 2026 | [Vote](https://gl.app/dao/balancer.eth/proposals/0x7271327178bf9be6b2bfc98eb38b76bfe4416248ea557fea34a65cd8c139dc10) |

## Hyperliquid sources

The case study is new in this edition. **Opened:** every linked page, including Hyperliquid's docs. **Onchain:** everything in [Appendix D](appendix-d-onchain-proof.md#hyperliquid).

| Claim | Finding | Evidence |
|---|---|---|
| 31% of HYPE was airdropped | 27.1% reached users at genesis (270.9M to 94,019 addresses) | Onchain. The labels on non-user balances are inferred from their size |
| HIP-3 opened listing to anyone | True, but one deployer holds 98% of its open interest | Onchain |

## Confirmed

| Where | Claim | Evidence |
|---|---|---|
| Aave | 52,964 WETH of bad debt remains on Ethereum Core | Onchain |
| Morpho | No protocol fee can be collected on Morpho Blue: the fee recipient is unset | Onchain |
| Uniswap | More than 100M UNI has been burned (116.4M) | Onchain |
| Curve | Convex controls about half of veCRV (54.9%) | Onchain |
| Curve | TVL peaked at $24.3B on 5 January 2022 | Data |
| Pendle | TVL peaked at $13.39B on 19 September 2025, and at $6.7B in June 2024 | Data |
| EigenCloud | The points-era peak was $20.1B, on 6 June 2024 | Data |
| Morpho | $175M raise in June 2026, co-led by Paradigm, a16z crypto and Ribbit, at up to $2B | Opened |
| Pendle | sPENDLE replaced vePENDLE in January 2026 | Opened |
| Lido | LDO launched with a 0.4% airdrop to early stakers | Opened |

## Still open

| Where | Question |
|---|---|
| Ethena | Who pays for Ethena Pay's reward boost, and how many people use it? Ethena has not disclosed either |
| Ethena | How large is Tether's planned investment, and when does it close? Not disclosed |
| Aave | Is there an official Merit retirement post? |
| EigenCloud | Will the Protocol Council approve ELIP-21? Still a draft at the end of December |
| Sky | How much of Keel's $500M was actually deployed? |
| Maple | Why does the syrupUSDC contract show $641M when coverage says $2.36B? |
| Sky | Why does Sky report $9.70B USDS at Q3 when DefiLlama shows $6.67B? |
| Hyperliquid | Why is trade[XYZ] open interest $4.5B on Hyperliquid's API and $2.3B on DefiLlama? |
| Spark | Is the $170M revenue figure gross income before Sky's share? |

**Watch for circular sources.** One search for Lido's early incentives returned this repository as the evidence. If a page cites this playbook, or repeats its wording, it does not count as a source.
