---
protocol: Morpho
category: Lending infrastructure
tvl_snapshot: "$8.8B (29 Dec 2026 DefiLlama; $7.0B on 10 July 2026, same method)"
gtm_archetype: Embedded B2B (infrastructure)
main_channels: Exchanges, custodians, curators
incentive_style: Surgical Merkl campaigns
---

# Morpho: The Pure B2B Play, Sell Through Everyone Else's App

## Founding wedge

Morpho (2022) launched not as a competitor to Aave/Compound but as an optimizer on top of them: matching lenders and borrowers peer-to-peer at better rates, falling back to the underlying pool otherwise. Users kept the incumbents' security and liquidity; Morpho took the efficiency spread. It inherited trust instead of having to build it.

## GTM & growth levers

- **Unbundle risk into a partner ecosystem.** Morpho Blue reduced the protocol to a minimal, immutable primitive. Risk management moved to curated vaults run by third parties (Steakhouse Financial, Gauntlet and others; [design](https://morpho.org/blog/introducing-metamorpho-permissionless-lending-vaults-on-morpho-blue)). Curators can charge management and performance fees ([Morpho](https://morpho.org/blog/curators-explained)), though some vaults charge none ([Gauntlet](https://morpho.org/stories/gauntlet)). That is a commissioned salesforce.
- **Partner legibility as an asset.** Morpho's modular structure makes it clear to enterprise partners who owns risk, who curates markets, and where the protocol boundary sits. That legibility directly reduces partner-side regulatory friction: a compliance team can draw the line between Morpho's immutable primitive and curator-controlled risk. It is a large part of why exchanges and custodians are willing to embed it.
- **Surgical incentives**: targeted reward campaigns (via Merkl) to bootstrap specific markets and vaults. Never broad emissions. MORPHO launched non-transferable, prioritizing alignment over speculation.
- **Product roadmap as enterprise GTM**: Morpho V2 (2025) previewed intent-based fixed-rate, fixed-term loans; Midnight shipped it, launching on Base on 21 July 2026 with one pair, cbBTC/USDC, and a few maturities ([Morpho](https://morpho.org/blog/now-live-morpho-midnight), [Cointelegraph](https://cointelegraph.com/news/morpho-midnight-fixed-rate-lending-base)). Fixed rates and real maturity dates are the primitive institutional credit needs: repo-style terms, RWA-compatible structuring, the kind of predictability variable-rate DeFi never offered TradFi allocators.

## Distribution channels

The **"DeFi mullet"** (fintech front end, DeFi back end) at scale. Coinbase launched BTC-backed loans powered by Morpho in January 2025 ([The Block](https://www.theblock.co/news/markets/2025-01-16-coinbase-bitcoin-backed-onchain-loans-morpho-335007)) and passed $1B originated that year ([The Block](https://www.theblock.co/post/373032/coinbase-tops-1-billion-in-bitcoin-backed-onchain-loans-via-morpho)). It then added USDC lending through Steakhouse-curated vaults ([Morpho](https://morpho.org/blog/morpho-is-now-powering-usdc-lending-on-coinbase)). By September 2026 more than $1.4B of those loans were outstanding ([The Block](https://www.theblock.co/news/defi/2026-09-22-coinbase-fixed-rate-bitcoin-loans-morpho-midnight-416050)). The same embed runs at exchanges and brokers ([Crypto.com](https://morpho.org/stories/crypto-com), [Bitget](https://morpho.org/stories/bitget), [Bitpanda](https://morpho.org/stories/bitpanda/)) and wallets ([Ledger](https://morpho.org/stories/ledger), [Trust Wallet](https://morpho.org/blog/the-morpho-effect-may-2025), [Safe](https://morpho.org/stories/safe)). [Gemini, Kraken and World](https://morpho.org/stories/) are also on Morpho's customer list. Custodians followed: [Anchorage Digital](https://morpho.org/blog/morpho-now-available-to-institutional-clients-via-anchorage-digital), [Taurus](https://morpho.org/blog/taurus-integrates-morpho-enabling-institutional-access-to-onchain-lending) and [Ledger Enterprise](https://morpho.org/blog/the-morpho-effect-february-2026). These are Morpho's own accounts of its partners.

Validation followed the channel: in June 2026 the Morpho Association raised $175M co-led by Paradigm, a16z crypto, and Ribbit Capital at up to $2B valuation, with Apollo Funds, Circle Ventures, VanEck and Ledger Cathay participating ([The Block](https://www.theblock.co/news/deals/2026-06-09-morpho-raises-175m-paradigm-a16z-crypto-ribbit-capital-404111), [Fortune](https://fortune.com/2026/06/09/morpho-fundraise-a16z-crypto-paradigm-ribbit-capital-175-million/)). The investor mix mirrors the B2B thesis.

New products reuse the same channel instead of building a new one. Midnight had no confirmed Coinbase integration at launch. It got one two months later (see the December update).

## Update: December 2026

Where this section and the text above disagree, this section is newer. How each source was checked: [Appendix E](../appendix-e-claim-audit.md).

- **Coinbase did adopt Midnight.** Fixed-rate, bitcoin-backed USDC loans launched on 22 September 2026 ([The Block](https://www.theblock.co/news/defi/2026-09-22-coinbase-fixed-rate-bitcoin-loans-morpho-midnight-416050), [Morpho](https://morpho.org/blog/coinbase-launches-fixed-rate-crypto-backed-loans-powered-by-morpho-midnight)). That settles the open question above: the existing embed carried the new product two months after launch.
- **Midnight is real, small and already volatile.** DefiLlama shows it peaking at $229M on 18 November 2026 and falling to $85.5M by 29 December, about 1% of Morpho ([snapshot](../../data/snapshots/2026-12-29-defillama.csv), [DefiLlama](https://api.llama.fi/protocol/morpho-midnight)).
- **The protocol still earns nothing.** DefiLlama shows $37.8M in fees over 30 days and $0 of protocol revenue ([snapshot](../../data/snapshots/2026-12-29-defillama.csv)). On 7 December co-founder Paul Frambot said all three of its fee mechanisms were off, and that the Morpho Association would open a debate on turning them on. He wants the proceeds spent on growth and set out no payouts to holders ([crypto.news](https://crypto.news/morpho-protocol-fee-switch-debate/)). Onchain, Morpho Blue's fee recipient is still the zero address, so no fee can be collected ([Appendix D](../appendix-d-onchain-proof.md)).
- **It is growing in a shrinking market.** TVL rose 25% from 10 July to 29 December, from $7.0B to $8.8B, and hit a record $11.6B on 5 November ([TVL history](../../data/snapshots/2026-12-29-tvl-history.csv)). The July edition's $10.8B appears to include borrowed funds, as Aave's did.

## GTM lessons (inference)

- If incumbents own trust, build on top of them first and capture the spread.
- Turn your riskiest function (risk management) into a partner channel with aligned fees.
- The lesson is not "embed into Coinbase." It is "become low-friction infrastructure that makes major brands comfortable outsourcing the onchain layer." One flagship embed derisks the category for every subsequent enterprise buyer.
- Free infrastructure wins distribution first and leaves pricing for later. Morpho has not yet shown that its partners stay once it charges.
