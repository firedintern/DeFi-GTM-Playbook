# Cross-Protocol Synthesis: The DeFi GTM Playbook Patterns

## The evolution of the incentive stack

Three eras are visible across these fifteen stories.

- **Era 1, liquidity mining (2020-21)**: Compound-style emissions, adopted by Aave and countered by Uniswap's retroactive airdrop. Effective but mercenary.
- **Era 2, points and seasons (2023-25)**: Ethena, EigenLayer, ether.fi, Spark, and Maple's Syrup ran pre-token point campaigns: deferred, off-balance-sheet, expectation-priced incentives tuned toward high-value behaviors before committing token supply.
- **Era 3, revenue-backed and embedded growth (2025 onward)**: Sky's RWA-funded savings rates, Aave's sGHO, Maple's revenue-funded buybacks and Drips retirement, and B2B2C integrations. Incentives funded by real cash flow, distribution through platforms rather than campaigns.

## What changed by December 2026

DeFi TVL fell to [$55.8B on 6 December 2026](https://api.llama.fi/v2/historicalChainTvl), its lowest since February 2024, from $166.8B in October 2025. Much of that is falling token prices, not withdrawals. It is still the first real stress test of the patterns below (inference from the updated case studies).

- **Held up: embedded distribution.** [Morpho](protocols/morpho.md)'s TVL grew 25% between July and December and hit a record in November, and Coinbase adopted its new product within two months. [ether.fi](protocols/etherfi.md)'s card volume nearly tripled between January and November, though its profit after cashback is unproven.
- **Held up: revenue sharing by rule.** [Uniswap](protocols/uniswap.md), [Sky](protocols/sky-maker.md), [Maple](protocols/maple-finance.md) and [Pendle](protocols/pendle.md) all run rules-based burns or buybacks. The rules are procyclical, so they shrink in bad months.
- **Broke: composability as a free lunch.** The April Kelp exploit turned an integration into bad debt at [Aave](protocols/aave.md), and almost half of Aave's TVL left within a week. Every listed collateral is also a risk channel.
- **Broke: category creation without demand.** [EigenCloud](protocols/eigencloud.md) is winding down the platform it pivoted to, with almost no fee revenue to show for it.
- **New: trust now fails outside the contracts.** Kelp's bridge setup, Aave's contributor exits, [Ondo](protocols/ondo-finance.md)'s succession fight and Sky's illicit-flow report were all failures of operations or governance, not of the core protocol code.

## Incentive architecture quality: mercenary TVL vs. durable loops

The dividing line across every case: **incentives create value only when they unlock a loop that persists after reward intensity falls.** The test is retention through utility, not acquisition through novelty.

High-quality examples: [Lido](protocols/lido.md)'s Curve subsidies (bought credible liquidity, which integrations then made permanent); [Uniswap](protocols/uniswap.md)'s airdrop (rewarded past behavior, so it selected real users); [Morpho](protocols/morpho.md)'s Merkl campaigns (seed one market, then let curator economics sustain it); [Ethena](protocols/ethena.md)'s points (rewarded the composability loops that outlived the campaign); [Maple](protocols/maple-finance.md)'s move to allocate a set share of protocol revenue to SYRUP buybacks (about 25% at first, 10-30% by rule since July 2026) and retire Drips (incentives shift from renting TVL to compounding it).

Low-quality, from the same set: [Spark](protocols/spark.md)'s TVL swings with campaign cycles; [EigenLayer](protocols/eigencloud.md)'s TVL is down 84% from its points-era peak, and 58% measured in ETH; [Sky](protocols/sky-maker.md)'s migration left two stablecoins where it wanted one, with $3.7B of DAI still in use two years on; [Curve](protocols/curve.md)'s ~96% drawdown from its January 2022 peak as emissions-priced liquidity lost to revenue-backed and embedded models; [Pendle](protocols/pendle.md)'s ~96% drawdown from its September 2025 peak, since a venue priced off other protocols' incentive cycles decays when those cycles turn. Same instrument, opposite outcomes. The difference is whether the subsidy targets a structural doubt or simulates product-market fit.

A related lens: incentive quality is inseparable from which risk rung the yield sits on. A protocol advertising an aggressive APY without disclosing the leverage, counterparty, or liquidity risk behind it is running the same failure mode as an unanchored subsidy, just priced through risk instead of through emissions. See [Appendix C: the risk ladder](appendix-c-risk-ladder.md) for the eight-rung breakdown and which case studies sit on which rung.

## GTM archetype map

| Protocol | Primary wedge | GTM archetype | Main channels | Incentive style |
|---|---|---|---|---|
| [Aave](protocols/aave.md) | Pooled money markets | Embedded B2B2C | Wallets, fintechs, white-labels, institutions | Late LM; targeted rewards (Merit, then Merkl) |
| [Lido](protocols/lido.md) | Liquid staking wrapper | Liquidity-first | DeFi integrations; custody workflows | Bridge subsidies (Curve LDO) |
| [Morpho](protocols/morpho.md) | Rate optimization → primitive | Embedded B2B (infra) | Exchanges, custodians, curators | Surgical Merkl campaigns |
| [Sky](protocols/sky-maker.md) | Decentralized stablecoin | Monetary distribution | Collateral status; Stars; savings rates | Revenue-funded yield (DSR) |
| [Spark](protocols/spark.md) | Subsidized rates + savings | Capital seeding | Parent ecosystem; multichain savings | Seeded liquidity; points seasons |
| [EigenCloud](protocols/eigencloud.md) | Restaking (new category) | Category creation | LRT issuers; AVS ecosystem | Points-before-token; caps |
| [Ethena](protocols/ethena.md) | Yield-bearing dollar | Points meta + CEX rails | CEX collateral/pairs; loop venues | Seasonal points on loops |
| [Maple](protocols/maple-finance.md) | Onchain institutional credit | Institution-first + retail wrapper | Delegates' networks; Syrup integrations | Points retired; revenue buybacks |
| [JustLend](protocols/justlend.md) | Tron default money market | Ecosystem-sponsored default | Tron wallets; founder promotion | Ecosystem subsidy |
| [Ondo](protocols/ondo-finance.md) | Tokenized treasuries | Compliance-first institutional | Custodians, exchanges, 14 chains | Minimal; product yield |
| [ether.fi](protocols/etherfi.md) | LRT with key control | Narrative surfing + points | Points economy → consumer fintech | Stacked/seasonal points |
| [Uniswap](protocols/uniswap.md) | Permissionless AMM | Developer platform | Aggregators, API, hooks, own chain/L2 | One retroactive airdrop; grants |
| [Curve](protocols/curve.md) | Stable-asset AMM | Incentive marketplace (ve) | Pool integrations; bribe market | Gauge-directed emissions |
| [Pendle](protocols/pendle.md) | Yield tokenization (PT/YT) | Meta-yield venue | Collateral listings; issuer campaigns | Rides others' points; vePENDLE to sPENDLE |
| [Hyperliquid](protocols/hyperliquid.md) | Onchain order book at exchange speed | Owned venue, opened to builders | Own app; wallets (builder codes); HIP-3 deployers | Points, one airdrop; fee-funded buybacks |

## Recurring strategic patterns

- **Subsidize doubt, not desire** (Lido). The highest-ROI incentive spend targets the specific fear blocking adoption: exit liquidity, safety, compliance.
- **Composability is distribution.** stETH into Aave/Maker, USDe into [Pendle](protocols/pendle.md) loops, syrupUSDC into money markets, Morpho under Coinbase. The BD org in a DeFi protocol is effectively the growth org.
- **Embedded distribution is the dominant endgame.** The mature winners grow through other people's interfaces: Lido through custodians, Aave through wallets and white-labels, Morpho through exchanges, Ethena through CEXs, Uniswap through routers and developers. The GTM question is no longer "how do we get users to our app?" but "whose interface, custody stack, or workflow can carry our economic engine?"
- **Default-asset network effects are the deepest moat, and the most fragile to self-inflicted damage** (DAI outliving its own replacement; stETH's and UNI's endurance).
- **Category creation compresses CAC to zero** (EigenLayer, Ethena), but narrative TVL churns when yields normalize. Corollary: yield engines built on cyclical sources (funding-rate basis for Ethena, points expectations for EigenLayer) need structural hedges. Ethena's TradFi wrappers (iUSDe, USDtb) are best read as GTM risk hedges, not expansion moves. Its planned Converge chain never launched.
- **Capital as GTM** (Spark, Keel; JustLend by sponsorship): seeded liquidity and honored rates beat advertised APYs. Sustainable only when backed by parent revenue. Ecosystem sponsorship (JustLend) is the same pattern with a chain, not a protocol, as the parent.
- **Institutionalization is a distribution upgrade, not a separate category.** In most cases the product barely changes; the access path does. Custody workflows (Lido and Anchorage), permissioned wrappers (Aave Horizon, Ethena iUSDe), compliance-native design (Ondo, Maple). Custody, governance controls, and reporting standards are the new distribution rails.
- **Trust is a growth asset, and decentralization is part of it.** Surviving cycles without a major exploit compounds into distribution power (Uniswap, Maker). Aave belonged on this list until April 2026, when bad collateral from Kelp left it with a nine-figure shortfall. Underwriting failure is the converse proof (Maple 2022). Proactive decentralization (Lido DVT/CSM, dual governance) defuses the concentration critiques that cap institutional adoption.
- **Escape velocity requires a second act.** Uniswap to Unichain/hooks, ether.fi to neobanking, Aave to consumer app plus stablecoin, Maple to retail Syrup. Category leadership decays; winners re-platform from strength. EigenLayer to cloud is the counterexample: the second act never found paying demand and is being wound down.
- **Win the venue, then rent out its edges.** [Hyperliquid](protocols/hyperliquid.md) built one deep order book, then let wallets own the front end and deployers own the listings, each paid from the flow they bring. [Morpho](protocols/morpho.md) runs the same split with curators. The catch is concentration: one deployer holds 98% of Hyperliquid's builder-made open interest.
- **Sell the emissions decision, and expect an aggregator to rent it back to you.** Curve's gauge votes turned "where do incentives go" into a market: customers became CRV/veCRV buyers, but Convex then captured the interface to that market itself. Designing a token your customers must accumulate outsources BD; it does not guarantee you keep the margin.
- **When incentives become a market, an aggregator captures the margin, and the pattern repeats at every layer.** Curve bred Convex; [Pendle](protocols/pendle.md) bred Penpie and Equilibria. Two layers, same mechanic: treat it as a law rather than an anecdote. If your token design creates a market for influence or boosted access, price in the aggregator that will form on top of you, or build that layer yourself first.

## Common GTM failure modes (anti-playbook)

- **Incentives not anchored in real yield or a structural doubt.** If the subsidy doesn't kill a specific adoption fear or sit on top of a real economic engine, TVL leaves when the rewards do (Spark's campaign-cycle swings; EigenLayer's 84% drawdown from its points-era peak).
- **Rebranding a network-effect asset without preserving habit.** Sky's USDS grew quickly, but next to DAI and not in place of it: DAI was growing again by August 2025, a year after the rebrand, and only fell once exchanges converted balances. Adoption lives in collateral conventions and user mental models, and those migrate slowly and expensively, not by contract.
- **Complexity as a cognitive tax on users and partners.** Sky's Endgame asks users to follow a new brand, two stablecoins, two governance tokens and a set of "Stars" (inference: no source found ties this to its slow adoption). Every layer a user or integration partner must understand narrows the funnel.
- **Underwriting or risk failure in credit protocols.** Maple's Orthogonal default shows that when trust in underwriting breaks, the growth loop dies alongside the balance sheet. In credit, risk management is the GTM.

## Archetypes not fully covered here

This report is TVL-anchored, so several GTM archetypes fall outside the case-study set but deserve naming, with their most distinctive mechanics.

- **Other perp DEXs** (GMX, dYdX, Lighter, Aster): trader and market-maker flywheels, fee rebates and points, and chain co-design. [Hyperliquid](protocols/hyperliquid.md) now has its own case study; its rivals do not.
- **Solana chain-native GTM** (Jupiter, Kamino): more specific than "UX plus incentives." Jupiter's playbook includes a governance-gated launchpad (stake JUP for access to token launches), a recurring annual airdrop ("Jupuary", nearly 700M JUP in January 2025, [The Block](https://www.theblock.co/post/336297/jupiter-to-distribute-over-600-million-in-jupuary-airdrop-today)) instead of one-off events, and roll-up acquisitions such as [Rain.fi](https://cryptobriefing.com/jupiter-credit-market-acquisition) as a distribution tactic. Recurring, predictable rewards change farmer behavior versus single retroactive drops. This report touches Solana via Keel's Tokenization Regatta and Ethena's integrations, but the chain-native pattern deserves its own study.
- **Router/aggregator GTM** (1inch, LiFi, bridge aggregators): selling best execution and integrating everywhere. Little TVL by design; the GTM variable is routing share and partnership depth.
- **TradFi-brand-led tokenization** (Securitize): excluded from the case-study set (see [Appendix A](appendix-a-methodology.md)), but worth contrast with [Ondo](protocols/ondo-finance.md). Its GTM mechanic is the inverse of Ondo's: BlackRock's existing brand and distribution do the customer acquisition, with Securitize as the rails. Ondo builds crypto-native distribution toward institutions; Securitize rides institutional distribution into crypto.
- **AI-agent distribution** (2026, emerging): PancakeSwap's Agent Studio, Bancor/Carbon's MCP server, and Injective's iAgent SDK target agent-to-agent rather than human-facing distribution: making a protocol easy for autonomous agents to discover and transact with. Too early to score, but it is a new channel that none of the fifteen human-GTM case studies capture.
- **veTokenomics status check**: the model itself is covered in depth via the [Curve](protocols/curve.md) and [Pendle](protocols/pendle.md) case studies, including the CRV/CVX and vePENDLE/Penpie-Equilibria meta-layers. Note the 2026 development beyond those two: Balancer lost [$128M](https://api.llama.fi/hacks) in a November 2025 exploit, [Balancer Labs announced its shutdown in March 2026](https://www.theblock.co/news/defi/2026-03-24-balancer-labs-shut-down-394797), and in April voters [narrowly backed](https://gl.app/dao/balancer.eth/proposals/0x7271327178bf9be6b2bfc98eb38b76bfe4416248ea557fea34a65cd8c139dc10) ending BAL emissions and veBAL fee payouts ([BIP-919](https://forum.balancer.fi/t/bip-919-bal-tokenomics-revamp/7001)). That did not save it: in September token holders voted to wind the protocol down ([Forklog](https://forklog.com/en/bal-holders-approve-balancer-shutdown)). Pendle itself replaced vePENDLE with a lock-free sPENDLE model in January 2026. The rigid multi-year-lock design is being displaced industry-wide; treat ve-style locks as a declining GTM pattern, not a current default.

## What separates winners from the rest

Four factors recur.

1. **A real yield or efficiency source under the incentives**: Ethena's basis trade, Sky's T-bills, Maple's credit spreads, Morpho's rate optimization. Growth survives the end of emissions.
2. **Incentives designed as an economy** (points others build on) rather than a rebate.
3. **Distribution partners with aligned economics**: curators, CEXs, fintechs, LRTs, pool delegates, who spend their own resources growing you. [Pendle](protocols/pendle.md) is the cleanest second-order case: it sits on top of everyone else's aligned-economics partners and captures leveraged demand from any points program anywhere, a stronger position than even Convex, which only captures one protocol's governance.
4. **Ruthless pivots executed from strength**: ETHLend to Aave, optimizer to Morpho Blue, LRT to neobank, undercollateralized to Maple 2.0.
