# Appendix C: The Risk Ladder

A protocol advertising a headline APY is making an implicit claim about risk, whether it says so or not. Two products at 8% APY are not the same offer if one carries smart-contract risk on a single audited lending pool and the other carries 3x liquidation risk on a looped position. **The right comparison is never APY-vs-APY. It is APY-per-unit-of-risk**, where the risk vector spans smart-contract risk (bugs, exploits), oracle risk (mispriced collateral), liquidity risk (cannot exit at NAV), counterparty risk (issuer or exchange fails), leverage risk (liquidation cascade), and adverse-selection risk (informed traders extract value from passive positions).

This matters for GTM, not just allocation, because **the risk rung a protocol sits on determines which customer segment it can actually sell to, and what that segment's incentive sensitivity looks like.** A protocol pitching 20%+ via looping is not competing for the same depositor as one pitching 4% via staking; it is recruiting a smaller, more risk-tolerant, and typically more mercenary segment, one that the [incentive-quality test](15-synthesis.md#incentive-architecture-quality-mercenary-tvl-vs-durable-loops) already treats with more suspicion. Framing a high-risk strategy as if it were a low-risk one is not a yield-marketing win; it moves a claim from misleading APY comparison into unpriced tail risk for whoever believes it.

## The eight-rung ladder (adapted from Re7 Capital, safest to most aggressive)

| Rung | Strategy | Indicative APY | Primary risks | Case studies on this rung |
|---|---|---|---|---|
| 1 | **Native staking**: deposit a PoS token (ETH, SOL) with a validator for protocol rewards | ~3-5% | Slashing, validator/operator risk | [Lido](protocols/lido.md) |
| 2 | **AMM liquidity provision**: deposit two assets into a Uniswap-style pool for swap fees | 2-15%, highly pool-dependent | Impermanent loss / LVR (informed traders extract value on price moves) | [Uniswap](protocols/uniswap.md), [Curve](protocols/curve.md) |
| 3 | **Yield-bearing stablecoins**: hold sUSDe, sUSDS, USDY | ~4-8% | Depends on the sub-type; inherits the risk of whatever backs the yield | [Ethena](protocols/ethena.md) (sUSDe), [Sky](protocols/sky-maker.md) (sUSDS), [Ondo](protocols/ondo-finance.md) (USDY) |
| 4 | **Lending**: deposit USDC/USDT/ETH on a money market for borrower interest | ~4-7% | Oracle risk, collateral quality, utilization spikes limiting withdrawals | [Aave](protocols/aave.md), [Morpho](protocols/morpho.md) |
| 5 | **Pendle Principal Tokens (PT)**: buy the fixed-yield half of a split position at a discount, hold to maturity | ~5-10% | Inherits the underlying yield-bearing asset's risk; liquidity risk if exiting before maturity | [Pendle](protocols/pendle.md) |
| 6 | **Tranched vaults**: vault yield split into a senior (fixed/preferred) and junior (residual/leveraged) tranche | 6-20%, tranche-dependent | Junior-tranche subordination in a loss; waterfall complexity | Not directly profiled in this set; closest analogue is [Maple](protocols/maple-finance.md)'s pool-delegate underwriting, which prices credit risk without a formal tranche structure |
| 7 | **Looping**: post a yield-bearing token as collateral, borrow stablecoins, buy more of the same token, repeat | 10-25%+ at 3-5x leverage | Liquidation cascade; multiplies incentive sensitivity (leveraged TVL leaves fast when rewards fall, see [B.2](appendix-b-glossary.md#b2-credit-leverage-and-looping)) | [Ethena](protocols/ethena.md)-style sUSDe looping through Aave/Morpho, [Pendle](protocols/pendle.md) PT/YT leverage |
| 8 | **Basis trading**: long spot, short the corresponding perpetual, capture the funding rate delta-neutral | 10-20%+ | Exchange counterparty risk, funding-rate reversal in a downtrend, execution slippage on unwind | [Ethena](protocols/ethena.md) |

## The GTM reading

- **Ethena and Pendle appear on three and two rungs respectively**, which is not a coincidence: both archetypes exist specifically to let a user (or another protocol) move up and down this ladder inside a single product. Ethena's sUSDe is rung 3 held plainly, rung 7 when looped, and the basis trade funding it is rung 8. Pendle lets a single yield source be split into a rung-5 fixed claim (PT) and, per [its case study](protocols/pendle.md#the-points-meta-symbiosis-ptyt-as-everyone-elses-leverage-venue), a leveraged claim (YT) that functions like rung 7. Selling access to *choose your rung* is itself a distribution strategy, not just a product feature.
- **A protocol's rung is a segmentation choice, whether deliberate or not.** [Lido](protocols/lido.md) competing at rung 1 and [JustLend](protocols/justlend.md) or [Aave](protocols/aave.md) competing at rung 4 are selling to depositors who want yield without actively managing risk; that is a much larger, stickier, and less mercenary market than rungs 6-8, and it shows up in this report's pattern that liquidity-first and lending archetypes built the deepest, most durable TVL bases (see [synthesis](15-synthesis.md#incentive-architecture-quality-mercenary-tvl-vs-durable-loops)).
- **High-rung strategies borrow credibility from low-rung ones.** Curve's stable AMM (rung 2) and Aave/Morpho's lending markets (rung 4) are the collateral venues that make looping (rung 7) possible at all; the safest rungs in this ladder are load-bearing infrastructure for the riskiest ones, which is why protocol integrations (Section B.1's ["composability" entry](appendix-b-glossary.md#b1-liquidity-trading-and-composability)) matter as much for risk transmission as for distribution.
- **Marketing a high rung with a low-rung framing is the tell** this appendix exists to catch. If a protocol's headline APY doesn't disclose which of the six risk categories it's asking a depositor to carry, that is the compliance-theater and metric-laundering pattern already flagged in the [anti-pattern flags](15-synthesis.md#common-gtm-failure-modes-anti-playbook), applied to yield marketing specifically rather than to TVL or AUM reporting.

## December 2026 note: rungs are connected

The April 2026 Kelp exploit moved a bridge failure in a restaking token into Aave's WETH pool ([case study](protocols/aave.md#update-december-2026)). Depositors who chose plain lending on rung 4 ended up exposed to a bridge they had never picked. A rung describes the product you bought, not everything it touches.

## Five checks before you trust an APY

Adapted from [DefiLlama's risk and yield guides](https://github.com/DefiLlama/defillama-skills). All five can be checked on DefiLlama or the protocol's own docs.

1. **Hack history.** Look at the protocol and at what it plugs into. [Aave](protocols/aave.md)'s worst loss came from Kelp's bridge. No recorded hack means none was recorded, not that the code is safe ([DefiLlama hacks list](https://api.llama.fi/hacks)).
2. **Oracle.** Find out what sets the price of the collateral, and what happens if it is wrong.
3. **Base yield against rewards.** Separate what borrowers or traders pay from what the protocol emits. Only the first survives when incentives end.
4. **Concentration.** Check how many depositors hold most of the money. In June 2026 four wallets held 39% of sUSDS ([Spark](protocols/spark.md)).
5. **Exit size.** Compare your position with the liquidity available today, not with TVL.

## Source and scope note

Ladder structure, rung ordering, and indicative APY ranges adapted from a public Re7 Capital risk-ladder framework ([May 2026 weekly](https://re7research.substack.com/p/the-weekly-18th-may-2026) is the closest public version we found). The APY ranges are Re7's or the July edition's, and were not re-measured. Case-study mappings, the GTM reading, and all cross-references to this report's other sections are original to this document. This appendix is a risk-literacy reference for reading the case studies, not investment advice; APY ranges are indicative and will drift (see [README](../README.md#methodology-and-how-to-read-claims)).
