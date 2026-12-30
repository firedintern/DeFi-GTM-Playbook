# Cross-Protocol Synthesis: The DeFi GTM Playbook Patterns

## The evolution of the incentive stack

The fifteen protocols went through three eras.

- **Era 1, liquidity mining (2020-21)**: Compound-style emissions, which Aave adopted and Uniswap answered with its retroactive airdrop. They worked, but the capital was mercenary.
- **Era 2, points and seasons (2023-25)**: Ethena, EigenLayer, ether.fi, Spark, and Maple's Syrup ran points campaigns before launching a token. Points let them reward the most valuable behaviors on the promise of a token, before committing any supply.
- **Era 3, revenue-backed and embedded growth (2025 onward)**: Sky's RWA-funded savings rates, Aave's sGHO, Maple's revenue-funded buybacks and Drips retirement, and B2B2C integrations. Real cash flow funds the incentives, and users arrive through platforms instead of campaigns.

## What changed by December 2026

DeFi TVL fell to [$55.8B on 6 December 2026](https://api.llama.fi/v2/historicalChainTvl), its lowest since February 2024, from $166.8B in October 2025. Much of that is falling token prices, not withdrawals, but it is still the first real stress test of the patterns below (inference from the updated case studies).

- **Held up: embedded distribution.** [Morpho](protocols/morpho.md)'s TVL grew 25% between July and December and hit a record in November, and Coinbase adopted its new product within two months. [ether.fi](protocols/etherfi.md)'s card volume nearly tripled between January and November, though its profit after cashback is unproven.
- **Held up: revenue sharing by rule.** [Uniswap](protocols/uniswap.md), [Sky](protocols/sky-maker.md), [Maple](protocols/maple-finance.md) and [Pendle](protocols/pendle.md) all run rules-based burns or buybacks. The rules are procyclical, so they shrink in bad months.
- **Broke: composability as a free lunch.** The April Kelp exploit turned an integration into bad debt at [Aave](protocols/aave.md), and almost half of Aave's TVL left within a week. Every listed collateral is also a risk channel.
- **Broke: category creation without demand.** [EigenCloud](protocols/eigencloud.md) is winding down the platform it pivoted to, with almost no fee revenue to show for it.
- **New: trust failed outside the contracts.** Kelp's bridge setup, Aave's contributor exits, [Ondo](protocols/ondo-finance.md)'s succession fight and Sky's illicit-flow report were all failures of operations or governance, not of the core protocol code.

## Incentive architecture quality: mercenary TVL vs. durable loops

In every case, **incentives create value only when they start a loop that keeps going after rewards fall.** Ask whether users stay because the product is useful, not whether they came because it was new.

**What worked:** [Lido](protocols/lido.md)'s Curve subsidies (bought credible liquidity, which integrations then made permanent); [Uniswap](protocols/uniswap.md)'s airdrop (rewarded past behavior, so it selected real users); [Morpho](protocols/morpho.md)'s Merkl campaigns (seed one market, then let curator economics sustain it); [Ethena](protocols/ethena.md)'s points (rewarded the composability loops that outlived the campaign); [Maple](protocols/maple-finance.md)'s move to allocate a set share of protocol revenue to SYRUP buybacks (about 25% at first, 10-30% by rule since July 2026) and retire Drips (so its incentives stop renting TVL and start to compound).

**What didn't:** [Spark](protocols/spark.md)'s TVL swings with campaign cycles; [EigenLayer](protocols/eigencloud.md)'s TVL is down 84% from its points-era peak, and 58% measured in ETH; [Sky](protocols/sky-maker.md)'s migration left two stablecoins where it wanted one, with $3.7B of DAI still in use two years on; [Curve](protocols/curve.md)'s ~96% drawdown from its January 2022 peak as emissions-priced liquidity lost to revenue-backed and embedded models; [Pendle](protocols/pendle.md)'s ~96% drawdown from its September 2025 peak, since a venue priced off other protocols' incentive cycles decays when those cycles turn. The instrument is the same in both lists. It works when the subsidy answers a structural doubt, and fails when it stands in for product-market fit.

You also can't judge an incentive without knowing how risky the yield is. A protocol that advertises an aggressive APY without disclosing the leverage, counterparty, or liquidity risk behind it fails the same way as one with an unanchored subsidy. Its depositors pay in risk instead of emissions. See [Appendix C: the risk ladder](appendix-c-risk-ladder.md) for the eight-rung breakdown and which case studies sit on which rung.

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

- **Subsidize doubt, not desire** (Lido). Incentives earn the most when they go to the specific fear holding people back, such as exit liquidity, safety or compliance.
- **Composability is distribution.** stETH went into Aave and Maker, USDe into [Pendle](protocols/pendle.md) loops, syrupUSDC into money markets, and Morpho under Coinbase. In a DeFi protocol, the BD team is effectively the growth team.
- **Mature protocols end up embedded.** The mature winners grow through other people's interfaces: Lido through custodians, Aave through wallets and white-labels, Morpho through exchanges, Ethena through CEXs, Uniswap through routers and developers. They used to ask how to get users to their app. Now they ask whose interface, custody stack, or workflow can carry their product.
- **Default-asset network effects are the deepest moat, and the most fragile to self-inflicted damage** (DAI outliving its own replacement; stETH's and UNI's endurance).
- **The newest move runs the other way, straight to consumers.** In H2 2026 [Ethena](protocols/ethena.md) launched a payments app, [Aave](protocols/aave.md) opened a savings app, and [ether.fi](protocols/etherfi.md) added stocks and loans to its card. All three grew inside other people's products first. The new Aave and Ethena apps pay boosted rates, so it is too early to say whether the users will stay (inference).
- **Category creation compresses CAC to zero** (EigenLayer, Ethena), but narrative TVL churns when yields normalize. Yield that comes from a cyclical source (funding-rate basis for Ethena, points expectations for EigenLayer) also needs a structural hedge. Ethena's TradFi wrappers (iUSDe, USDtb) are better understood as that hedge than as expansion. Its planned Converge chain never launched.
- **Capital as GTM** (Spark, Keel; JustLend by sponsorship): seeded liquidity and rates you honor beat advertised APYs, but this lasts only while a parent's revenue backs it. With JustLend, the parent is a chain instead of a protocol.
- **Institutionalization is a distribution upgrade, not a separate category.** In most cases the product barely changes and the way in does: custody workflows (Lido and Anchorage), permissioned wrappers (Aave Horizon, Ethena iUSDe), or compliance built in from the start (Ondo, Maple). Custody, governance controls, and reporting standards are how institutions now reach DeFi.
- **Trust is a growth asset, and decentralization is part of it.** Protocols that survive several cycles without a major exploit gain distribution from it (Uniswap, Maker). Aave belonged on this list until April 2026, when bad collateral from Kelp left it with a nine-figure shortfall. Maple's 2022 underwriting failure shows the same thing from the other side. Decentralizing early (Lido DVT/CSM, dual governance) answers the concentration criticism that keeps institutions away.
- **Leaders need a second act.** Uniswap moved to Unichain and hooks, ether.fi to neobanking, Aave to a consumer app and stablecoin, and Maple to retail Syrup. Category leadership decays, so winners move on while they are still strong. EigenLayer's move to cloud is the counterexample: it never found paying demand and is being wound down.
- **Win the venue, then rent out its edges.** [Hyperliquid](protocols/hyperliquid.md) built one deep order book, then let wallets own the front end and deployers own the listings, each paid from the flow they bring. [Morpho](protocols/morpho.md) runs the same split with curators. The risk is concentration: one deployer holds 98% of Hyperliquid's builder-made open interest.
- **Sell the emissions decision, and expect an aggregator to rent it back to you.** Curve's gauge votes turned "where do incentives go" into a market: customers became CRV/veCRV buyers, but Convex then captured the interface to that market. If your customers must accumulate your token, they do your BD for you, but you may not keep the margin.
- **When incentives become a market, an aggregator captures the margin, and the pattern repeats at every layer.** Curve led to Convex, and [Pendle](protocols/pendle.md) to Penpie and Equilibria. Treat it as a law, not an anecdote. If your token design creates a market for influence or boosted access, price in the aggregator that will form on top of you, or build that layer yourself first.

## Common GTM failure modes (anti-playbook)

- **Incentives not anchored in real yield or a structural doubt.** If the subsidy doesn't kill a specific adoption fear or sit on top of a real economic engine, TVL leaves when the rewards do (Spark's campaign-cycle swings; EigenLayer's 84% drawdown from its points-era peak).
- **Rebranding a network-effect asset without preserving habit.** Sky's USDS grew quickly, but next to DAI and not in place of it: DAI was growing again by August 2025, a year after the rebrand, and only fell once exchanges converted balances. A contract can convert tokens, but collateral conventions and user habits change slowly and at a cost.
- **Too much for users and partners to understand.** Sky's Endgame asks users to follow a new brand, two stablecoins, two governance tokens and a set of "Stars" (inference: no source found ties this to its slow adoption). Each extra layer that a user or integration partner has to understand loses some of them.
- **Underwriting or risk failure in credit protocols.** Maple's Orthogonal default shows that when trust in underwriting breaks, the growth loop dies alongside the balance sheet. In credit, risk management is the GTM.

## Archetypes not fully covered here

This report is TVL-anchored, so several GTM archetypes fall outside the case-study set. These are the main ones, with what makes each distinctive.

- **Other perp DEXs** (GMX, dYdX, Lighter, Aster): trader and market-maker flywheels, fee rebates and points, and chain co-design. [Hyperliquid](protocols/hyperliquid.md) now has its own case study; its rivals do not.
- **Solana chain-native GTM** (Jupiter, Kamino): this goes beyond "UX plus incentives." Jupiter's playbook includes a governance-gated launchpad (stake JUP for access to token launches), a recurring annual airdrop ("Jupuary", nearly 700M JUP in January 2025, [The Block](https://www.theblock.co/post/336297/jupiter-to-distribute-over-600-million-in-jupuary-airdrop-today)) instead of one-off events, and roll-up acquisitions such as [Rain.fi](https://cryptobriefing.com/jupiter-credit-market-acquisition) as a distribution tactic. Farmers behave differently when rewards are recurring and predictable than when there is a single retroactive drop. This report touches Solana via Keel's Tokenization Regatta and Ethena's integrations, but the chain-native pattern deserves its own study.
- **Router/aggregator GTM** (1inch, LiFi, bridge aggregators): these sell best execution and integrate everywhere. They hold little TVL by design, so what counts is their share of routing and the depth of their partnerships.
- **TradFi-brand-led tokenization** (Securitize): excluded from the case-study set (see [Appendix A](appendix-a-methodology.md)), but a useful contrast with [Ondo](protocols/ondo-finance.md), because it works the other way round. BlackRock's existing brand and distribution do the customer acquisition, with Securitize as the rails. Ondo builds crypto-native distribution toward institutions; Securitize rides institutional distribution into crypto.
- **AI-agent distribution** (2026, emerging): PancakeSwap's Agent Studio, Bancor/Carbon's MCP server, and Injective's iAgent SDK make a protocol easy for autonomous agents to find and transact with. It is too early to score, but none of the fifteen case studies, all aimed at humans, cover this channel.
- **veTokenomics status check**: the model itself is covered in depth via the [Curve](protocols/curve.md) and [Pendle](protocols/pendle.md) case studies, including the CRV/CVX and vePENDLE/Penpie-Equilibria meta-layers. Beyond those two, Balancer lost [$128M](https://api.llama.fi/hacks) in a November 2025 exploit, [Balancer Labs announced its shutdown in March 2026](https://www.theblock.co/news/defi/2026-03-24-balancer-labs-shut-down-394797), and in April voters [narrowly backed](https://gl.app/dao/balancer.eth/proposals/0x7271327178bf9be6b2bfc98eb38b76bfe4416248ea557fea34a65cd8c139dc10) ending BAL emissions and veBAL fee payouts ([BIP-919](https://forum.balancer.fi/t/bip-919-bal-tokenomics-revamp/7001)). That did not save it: in September token holders voted to wind the protocol down ([Forklog](https://forklog.com/en/bal-holders-approve-balancer-shutdown)). Pendle itself replaced vePENDLE with a lock-free sPENDLE model in January 2026. Rigid multi-year locks are being replaced across the industry, so treat ve-style locks as a pattern in decline, not a current default.

## What separates winners from the rest

Four things recur among the winners.

1. **A real yield or efficiency source under the incentives**: Ethena's basis trade, Sky's T-bills, Maple's credit spreads, Morpho's rate optimization. Growth survives the end of emissions.
2. **Incentives that work as an economy** (points others build on), not a rebate.
3. **Distribution partners with aligned economics**: curators, CEXs, fintechs, LRTs, pool delegates, who spend their own resources growing you. [Pendle](protocols/pendle.md) goes one step further. It sits on top of everyone else's partners and captures leveraged demand from any points program anywhere, a stronger position than even Convex, which only captures one protocol's governance.
4. **Ruthless pivots made from strength**: ETHLend to Aave, optimizer to Morpho Blue, LRT to neobank, undercollateralized to Maple 2.0.
