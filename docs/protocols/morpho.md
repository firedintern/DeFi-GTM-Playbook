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

Morpho launched in 2022 as an optimizer on top of Aave and Compound. It matched lenders and borrowers peer-to-peer at better rates, and fell back to the underlying pool when there was no match. Users kept the incumbents' security and liquidity, and Morpho took the efficiency spread. It inherited trust instead of having to build it.

## GTM & growth levers

- **Unbundle risk into a partner ecosystem.** Morpho Blue reduced the protocol to a minimal, immutable primitive. Risk management moved to curated vaults run by third parties (Steakhouse Financial, Gauntlet and others; [design](https://morpho.org/blog/introducing-metamorpho-permissionless-lending-vaults-on-morpho-blue)). Curators can charge management and performance fees ([Morpho](https://morpho.org/blog/curators-explained)), though some vaults charge none ([Gauntlet](https://morpho.org/stories/gauntlet)). In effect, they are a salesforce on commission.
- **Clear lines of responsibility.** Morpho's modular structure shows enterprise partners who owns risk, who curates markets, and where the protocol ends. A compliance team can draw the line between Morpho's immutable primitive and the risk curators control, which reduces regulatory friction for the partner. It is a large part of why exchanges and custodians are willing to embed it.
- **Targeted incentives**: reward campaigns (via Merkl) bootstrap specific markets and vaults, never broad emissions. MORPHO launched non-transferable, to put alignment ahead of speculation.
- **Product roadmap as enterprise GTM**: Morpho V2 (2025) previewed intent-based fixed-rate, fixed-term loans; Midnight shipped it, launching on Base on 21 July 2026 with one pair, cbBTC/USDC, and a few maturities ([Morpho](https://morpho.org/blog/now-live-morpho-midnight), [Cointelegraph](https://cointelegraph.com/news/morpho-midnight-fixed-rate-lending-base)). Institutional credit needs fixed rates and real maturity dates, for repo-style terms and for structuring RWAs. Variable-rate DeFi never offered TradFi allocators that predictability.

## Distribution channels

The **"DeFi mullet"** (fintech front end, DeFi back end) at scale. Coinbase launched BTC-backed loans powered by Morpho in January 2025 ([The Block](https://www.theblock.co/news/markets/2025-01-16-coinbase-bitcoin-backed-onchain-loans-morpho-335007)) and passed $1B originated that year ([The Block](https://www.theblock.co/post/373032/coinbase-tops-1-billion-in-bitcoin-backed-onchain-loans-via-morpho)). It then added USDC lending through Steakhouse-curated vaults ([Morpho](https://morpho.org/blog/morpho-is-now-powering-usdc-lending-on-coinbase)). By September 2026 more than $1.4B of those loans were outstanding ([The Block](https://www.theblock.co/news/defi/2026-09-22-coinbase-fixed-rate-bitcoin-loans-morpho-midnight-416050)). The same embed runs at exchanges and brokers ([Crypto.com](https://morpho.org/stories/crypto-com), [Bitget](https://morpho.org/stories/bitget), [Bitpanda](https://morpho.org/stories/bitpanda/)) and wallets ([Ledger](https://morpho.org/stories/ledger), [Trust Wallet](https://morpho.org/blog/the-morpho-effect-may-2025), [Safe](https://morpho.org/stories/safe)). [Gemini, Kraken and World](https://morpho.org/stories/) are also on Morpho's customer list. Custodians followed: [Anchorage Digital](https://morpho.org/blog/morpho-now-available-to-institutional-clients-via-anchorage-digital), [Taurus](https://morpho.org/blog/taurus-integrates-morpho-enabling-institutional-access-to-onchain-lending) and [Ledger Enterprise](https://morpho.org/blog/the-morpho-effect-february-2026). These are Morpho's own accounts of its partners.

In June 2026 the Morpho Association raised $175M co-led by Paradigm, a16z crypto, and Ribbit Capital at up to $2B valuation, with Apollo Funds, Circle Ventures, VanEck and Ledger Cathay participating ([The Block](https://www.theblock.co/news/deals/2026-06-09-morpho-raises-175m-paradigm-a16z-crypto-ribbit-capital-404111), [Fortune](https://fortune.com/2026/06/09/morpho-fundraise-a16z-crypto-paradigm-ribbit-capital-175-million/)). The mix of investors fits the B2B thesis.

New products reuse the same channel instead of building a new one. Midnight had no confirmed Coinbase integration at launch. It got one two months later (see the December update).

## Update: December 2026

Where the two disagree, trust this section over the text above. [Appendix E](../appendix-e-claim-audit.md) shows how each source was checked.

- **Coinbase did adopt Midnight.** Fixed-rate, bitcoin-backed USDC loans launched on 22 September 2026 ([The Block](https://www.theblock.co/news/defi/2026-09-22-coinbase-fixed-rate-bitcoin-loans-morpho-midnight-416050), [Morpho](https://morpho.org/blog/coinbase-launches-fixed-rate-crypto-backed-loans-powered-by-morpho-midnight)). That settles the open question above: the existing embed carried the new product two months after launch.
- **Midnight is real, small and already volatile.** DefiLlama shows it peaking at $229M on 18 November 2026 and falling to $85.5M by 29 December, about 1% of Morpho ([snapshot](../../data/snapshots/2026-12-29-defillama.csv), [DefiLlama](https://api.llama.fi/protocol/morpho-midnight)).
- **Robinhood became a second flagship embed.** Robinhood Earn, launched on 1 July 2026, lets eligible U.S. users lend USDG through Morpho vaults run by Steakhouse ([Crypto Briefing](https://cryptobriefing.com/morpho-robinhood-chain-defi-lending/)). It is the Coinbase model again: a large app keeps the customer and Morpho supplies the lending.
- **Existing vaults can now lend at fixed rates.** From 16 December, vaults holding over $5B can put deposits into Midnight, once each vault's curator accepts the adapter ([crypto.news](https://crypto.news/morpho-vaults-midnight-fixed-rate-lending/)). That could fix Midnight's small size without a new campaign.
- **The protocol still earns nothing.** DefiLlama shows $37.8M in fees over 30 days and $0 of protocol revenue ([snapshot](../../data/snapshots/2026-12-29-defillama.csv)). On 7 December co-founder Paul Frambot said all three of its fee mechanisms were off, and that the Morpho Association would open a debate on turning them on. He wants the proceeds spent on growth and set out no payouts to holders ([crypto.news](https://crypto.news/morpho-protocol-fee-switch-debate/)). Onchain, Morpho Blue's fee recipient is still the zero address, so no fee can be collected ([Appendix D](../appendix-d-onchain-proof.md)).
- **It is growing in a shrinking market.** TVL rose 25% from 10 July to 29 December, from $7.0B to $8.8B, and hit a record $11.6B on 5 November ([TVL history](../../data/snapshots/2026-12-29-tvl-history.csv)). The July edition's $10.8B appears to include borrowed funds, as Aave's did.

## GTM lessons (inference)

- If incumbents own the trust, build on top of them first and earn the spread.
- Hand your riskiest function (risk management) to partners, and pay them in fees that keep them aligned with you.
- Become infrastructure that big brands are comfortable outsourcing their onchain layer to. After one flagship embed like Coinbase, every later enterprise buyer sees less risk.
- Free infrastructure wins distribution first and leaves pricing for later. Morpho has not yet shown that its partners stay once it charges.
