---
protocol: EigenCloud (EigenLayer)
category: Restaking
tvl_snapshot: "$3.2B (29 Dec 2026 DefiLlama; $4.7B on 10 July 2026, same method)"
gtm_archetype: Category creation
main_channels: LRT issuers; AVS ecosystem
incentive_style: Points-before-token; deposit caps
---

# EigenCloud (EigenLayer): Category Creation as GTM

## Founding wedge

EigenLayer invented "restaking": staked ETH re-pledged to secure additional services (AVSs), letting new networks rent Ethereum's security. The GTM began as an academic artifact. Sreeram Kannan's whitepaper and university credibility created a narrative category before a single deposit. a16z's $100M came later, in [February 2024](https://www.theblock.co/news/deals/2024-02-22-andreessen-horowitz-invests-100-million-in-restaking-project-eigenlayer-bloomberg-278575), about eight months after deposits first opened.

## GTM & growth levers

- **Scarcity mechanics.** Deposits opened on 14 June 2023 with a cap of 9,600 staking tokens, about $17M ([The Block](https://www.theblock.co/post/234627/eigenlayer-goes-live-on-ethereum-with-initial-17-million-deposit-limit)). TVL was at $16M the next day ([DefiLlama history](../../data/snapshots/2026-12-29-history-checks.csv)). Each cap raise became an event: TVL accumulation as a recurring news cycle.
- **Points before token.** Restaking points (2023) accrued by amount × duration and became a currency other protocols built on. The entire liquid restaking (LRT) industry (ether.fi, Renzo, Kelp, Swell) existed to farm and tokenize EigenLayer points. **Downstream protocols became EigenLayer's salesforce**, spending their own incentives to market restaking. TVL peaked at $20.1B in June 2024 for the points era.
- **Two-sided marketplace seeding**: Eigen Labs shipped the first AVS itself (EigenDA) to prove demand-side utility, then let other AVSs pay operators and restakers in fees and airdrops. The EIGEN stakedrop (May 2024) rewarded the supply side: Season 1 allocated 5% of supply, a third of the 15% set aside for airdrops. Geo-blocks and non-transferable tokens drew a backlash ([The Block](https://www.theblock.co/news/defi/2024-04-30-eigenlayer-airdrop-faces-backlash-over-inability-to-move-tokens-and-blocked-jurisdictions-291657)). Days later the team added at least 100 EIGEN for each of 280,000 wallets ([Cointelegraph](https://cointelegraph.com/news/eigenlayer-airdrop-additional-eigen-token-days-after-backlash)).

## Distribution channels

Supply side: **LRT issuers and LSTs**. That was the real acquisition surface; most restakers never touched EigenLayer directly. Demand side: **AVS ecosystem BD**. Every AVS launch recruited its own community into the EigenLayer economy.

## Current phase

With the yield narrative fading, Eigen Labs rebranded to **EigenCloud** in June 2025, backed by a $70M token purchase from a16z crypto ([The Block](https://www.theblock.co/news/deals/2025-06-17-a16z-crypto-eigen-token-eigencloud-358511)): a "verifiable cloud" spanning EigenDA, EigenCompute, and EigenVerify. This is a pivot from incentive-driven TVL to developer-platform GTM, selling verifiability to builders rather than yield to stakers. By 10 July 2026 TVL was $4.7B, 77% below the points-era peak.

## Update: December 2026

Where this section and the text above disagree, this section is newer. How each source was checked: [Appendix E](../appendix-e-claim-audit.md).

- **The cloud pivot is being unwound.** On 17 December 2026 Eigen Labs proposed focusing on AI, winding EigenDA down by Q1 2027, and leaving EigenLayer in security-and-maintenance mode ([The Block](https://www.theblock.co/news/markets/2026-12-17-eigen-labs-proposes-ending-token-inflation-scaling-back-crypto-operations-focus-on-ai-455974)). EigenVerify and EigenAI are reported as already closed ([crypto.news](https://crypto.news/eigenlayer-end-eigen-issuance-ai-pivot/)). EigenDA and EigenVerify were two of the three products named in "Current phase" above.
- **Emissions may end too.** ELIP-21 would cut EIGEN issuance from about 122.9M a year to zero and burn nearly 60M tokens. Eigen Labs is targeting 1 February ([The Block](https://www.theblock.co/news/markets/2026-12-17-eigen-labs-proposes-ending-token-inflation-scaling-back-crypto-operations-focus-on-ai-455974)). It still needed Protocol Council approval ([crypto.news](https://crypto.news/eigenlayer-end-eigen-issuance-ai-pivot/)).
- **Demand never caught up with supply.** DefiLlama records about $0.1M in fees over 30 days on $3.2B restaked ([snapshot](../../data/snapshots/2026-12-29-defillama.csv)).
- **The dollar chart hid the decline.** TVL peaked at $20.1B in June 2024, then set a higher record of $22.1B in August 2025, after the rebrand. That second peak was ETH's price. In ETH terms, restaked assets topped out at 5.4M in June 2024 and are now 2.3M, a 58% drop. In dollars it is down 85% ([TVL history](../../data/snapshots/2026-12-29-tvl-history.csv); ETH amounts from DefiLlama's [EigenCloud data](https://api.llama.fi/protocol/eigencloud)).

## GTM lessons (inference)

- Creating the category means owning its vocabulary. Every "restaking" conversation marketed EigenLayer.
- Points that other protocols can build products on turn your incentive program into an economy.
- Narrative-driven TVL is fast in and fast out. The platform pivot is the tell that incentives bought attention, not retention.
- Track deposits in the asset, not in dollars. A rising ETH price made restaking look healthy a year after deposits had peaked.
- Supply-side growth is not a market. $3.2B of security with almost no fee-paying demand is the clearest two-sided failure in this set.
