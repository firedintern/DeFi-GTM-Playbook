# Appendix B: Key Mechanics & Terms (GTM Grammar)

This glossary covers only the mechanics that drive the growth loops in the case studies, and says why each one matters for GTM. If you are new to DeFi, skim it before the [protocol case studies](01-market-snapshot.md).

## B.1 Liquidity, trading, and composability

- **Liquidity pool (LP) and LP token.** A smart contract holding assets for trading; depositors receive LP tokens representing their share. For GTM, LP tokens are what incentives (emissions, points) attach to, and they can be reused as collateral or in other strategies.
- **Automated Market Maker (AMM).** A DEX that prices trades with a formula instead of an order book. Matters because permissionless pool creation ([Uniswap](protocols/uniswap.md)) turns every token launch into a distribution event for the DEX.
- **Slippage and impermanent loss.** Slippage: the gap between expected and executed price. Impermanent loss: LP underperformance when prices move away from the pool's initial ratio. Both make a pool less attractive, which is why protocols subsidize liquidity ([Lido](protocols/lido.md) on [Curve](protocols/curve.md)) or engineer efficiency (Uniswap v3 concentrated liquidity).
- **Aggregator / router.** Tools (1inch, UniswapX) that route orders across venues for best execution. Routers are distribution channels: once a major aggregator integrates you, your liquidity gets used, not parked. An incentive-market aggregator is something else (Convex on Curve, Penpie and Equilibria on Pendle). It captures the interface to someone else's emissions market and routes no trades. See [B.6](#b6-governance-tokenomics-and-bribes).
- **Composability.** Plugging protocols and positions into each other like Lego. Nothing in this report matters more for GTM: integrations are how stETH, USDe, and syrupUSDC became default building blocks.

## B.2 Credit, leverage, and looping

- **Collateral and overcollateralized lending.** Collateral is the asset pledged against a loan; overcollateralized means the collateral is worth more than the loan. Conservative collateralization is part of the safety brand that makes deposits sticky ([Aave](protocols/aave.md)).
- **Looping.** Borrow against a deposit, redeposit the proceeds, repeat. It multiplies TVL and points per user, which is why it is central to [Ethena](protocols/ethena.md)-style growth. It also makes TVL more sensitive to incentives, because leveraged TVL leaves fast when rewards fall.
- **Undercollateralized credit / pool delegates.** Loans underwritten by professional delegates who stake first-loss capital and set terms ([Maple](protocols/maple-finance.md) pre-2.0). Underwriting quality is the growth strategy, and when it fails, the growth loop collapses with it.

## B.3 Staking, restaking, LSTs, and LRTs

- **Staking.** Locking tokens to secure a network for rewards. Protocols compete on how liquid and reusable they can make the staked position.
- **Liquid staking token (LST).** A transferable token representing staked assets plus rewards (stETH). It lets people use their staked assets elsewhere, which makes possible the integration loops described in the [Lido case study](protocols/lido.md).
- **Restaking.** Re-pledging staked ETH to secure additional services ([EigenLayer](protocols/eigencloud.md)'s AVSs). Lets new networks rent Ethereum's security, and turned LRT issuers into a distribution layer for the platform.
- **Liquid restaking token (LRT).** A wrapped, circulating representation of restaked ETH ([ether.fi](protocols/etherfi.md)'s eETH). LRTs made stacked points and multi-protocol yield strategies possible.

## B.4 Yield farming, liquidity mining, and points

- **Yield farming.** Doing things in DeFi (LPing, lending, staking) for rewards. It gets a protocol started, and the question is always whether the rewards create durable loops or rent mercenary capital.
- **Liquidity mining (LM).** Emitting tokens to LPs or lenders based on capital supplied. Era 1 of the [incentive stack](15-synthesis.md#the-evolution-of-the-incentive-stack): effective but mercenary unless anchored to real yield or a safety brand.
- **Points programs / seasons.** Offchain points accrued for behaviors (depositing, looping, referring) over defined seasons, later converted to tokens via airdrop. Era 2: lets teams tune incentives toward high-value behaviors before committing token supply.
- **Retroactive airdrop.** Token distribution to past users based on historical activity ([Uniswap](protocols/uniswap.md)'s 400 UNI). It picks out real users and creates goodwill instead of paying mercenaries to show up.

## B.5 RWAs, stablecoins, and savings

- **Stablecoin.** A token holding stable value, fiat-backed (USDC, USDS) or synthetic (USDe). Most of DeFi runs on stablecoins, and being the default unit of account is one of the deepest moats.
- **Real-world assets (RWAs).** Offchain assets (T-bills, credit) tokenized onchain. RWA yield funds sustainable incentives ([Sky](protocols/sky-maker.md)'s DSR, [Spark](protocols/spark.md), [Ondo](protocols/ondo-finance.md), USDtb), underpinning Era 3.
- **Savings rate / savings vault.** Protocol-set yield on holding a stablecoin (DSR, sUSDS, sGHO). It directly raises demand for a stablecoin and keeps people holding it.

## B.6 Governance, tokenomics, and bribes

- **Governance token.** Voting rights over protocol parameters and treasury. Handing it out (LM, points, airdrops) both pays users and gives them a stake in the protocol.
- **veTokenomics, gauges, and bribes.** Vote-escrowed systems ([Curve](protocols/curve.md), [Pendle](protocols/pendle.md), Balancer): lock tokens for boosted voting power; gauges route emissions where votes direct them; bribes are side payments to voters. This is a market for distribution. Protocols without big treasuries can rent emissions in established ecosystems, but the growth is mercenary unless it is tied to lasting utility. The full case studies are [Curve](protocols/curve.md) (the CRV/CVX layer) and [Pendle](protocols/pendle.md) (vePENDLE and its own Convex-style aggregators, Penpie and Equilibria). The model is in decline as of 2026 (Balancer began phasing out veBAL in April and later voted to wind down; Pendle itself moved to lock-free sPENDLE in Jan 2026; see the [synthesis](15-synthesis.md#archetypes-not-fully-covered-here)).
- **Buyback-and-burn / revenue buybacks.** Using protocol revenue to repurchase (and sometimes burn) the token. When real revenue funds it ([Maple](protocols/maple-finance.md)'s SYRUP program), the token becomes a credible claim on what the protocol earns, which gives holders a reason to stay.

## B.7 Reading the numbers

Most disputes about DeFi data come from two people using one word for two things. This playbook uses DefiLlama's definitions. The checks below come from [DefiLlama's own analysis guides](https://github.com/DefiLlama/defillama-skills).

- **TVL.** Assets sitting in a protocol, net of what has been borrowed out. It is a balance on a date, so never add TVL across dates. It also moves with token prices: compare in ETH or units before calling a rise "growth" ([EigenCloud](protocols/eigencloud.md)).
- **Deposits (or supplied).** Usually includes funds that were then lent out, so it is larger than TVL. [Aave](protocols/aave.md) ended 2025 with $55B of deposits and $30.5B of TVL.
- **AUM.** Whatever the issuer decides to count, often including offchain loans ([Maple](protocols/maple-finance.md)). Not comparable with TVL.
- **Fees, revenue, holder revenue.** Fees are everything users pay. Revenue is the part the protocol keeps after paying lenders, LPs and stakers. Holder revenue is the part that reaches token holders through buybacks, burns or payouts. [Morpho](protocols/morpho.md) has $37.8M of monthly fees and no revenue. [Sky](protocols/sky-maker.md) made $187M of revenue in a year and passed on $57M.
- **Minted and circulating supply.** A stablecoin contract can hold tokens nobody has borrowed. crvUSD shows 2.02B minted and $187M circulating ([Curve](protocols/curve.md)).
- **Volume and open interest.** Volume is a flow over a period. Open interest is a balance at a moment. For trading venues, both say more than TVL ([Hyperliquid](protocols/hyperliquid.md)).
- **Estimates and blanks.** Some tracked revenue is modeled, not measured: [ether.fi](protocols/etherfi.md)'s card revenue is spending times a flat 1.38%. And a missing value means "not tracked", not zero.
- **Incentives against revenue.** If a protocol pays out more in rewards than it earns, treat its TVL as rented until rewards fall and deposits stay.

## B.8 Ecosystem and GTM slang

- **DeFi mullet.** Fintech front end, DeFi back end (Coinbase loans powered by [Morpho](protocols/morpho.md)). The protocol grows inside existing brands without owning the UX or finding the users itself.
- **Ecosystem-default status.** Being a chain's official or founder-backed default ([JustLend](protocols/justlend.md) on Tron). It can replace years of open-market GTM, but ties you to a single chain.
- **Mercenary capital.** Capital that follows the highest emissions or points with no loyalty. The [incentive-quality discussion](15-synthesis.md#incentive-architecture-quality-mercenary-tvl-vs-durable-loops) is all about avoiding it.
