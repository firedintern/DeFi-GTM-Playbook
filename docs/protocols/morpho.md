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

- **Unbundle risk into a partner ecosystem.** Morpho Blue (2023–24) reduced the protocol to a minimal, immutable primitive. Risk management moved to curated vaults run by third parties (Steakhouse Financial, Gauntlet and others; curators themselves now rank in DeFiLlama's top 20). Curators earn fees on deposits they attract. That is a commissioned salesforce.
- **Partner legibility as an asset.** Morpho's modular structure makes it clear to enterprise partners who owns risk, who curates markets, and where the protocol boundary sits. That legibility directly reduces partner-side regulatory friction: a compliance team can draw the line between Morpho's immutable primitive and curator-controlled risk. It is a large part of why exchanges and custodians are willing to embed it.
- **Surgical incentives**: targeted reward campaigns (via Merkl) to bootstrap specific markets and vaults. Never broad emissions. MORPHO launched non-transferable, prioritizing alignment over speculation.
- **Product roadmap as enterprise GTM**: Morpho V2 (2025) previewed intent-based fixed-rate, fixed-term loans; Midnight shipped it, launching publicly on Base on July 21, 2026 (cbBTC/USDC, the largest Morpho Blue market, across multiple maturities) after a months-long beta. Fixed rates and real maturity dates are the primitive institutional credit needs: repo-style terms, RWA-compatible structuring, the kind of predictability variable-rate DeFi never offered TradFi allocators.

## Distribution channels

The **"DeFi mullet"** (fintech front end, DeFi back end) at scale. Coinbase launched BTC-backed loans powered by Morpho in January 2025: $2B+ originated, expanded to USDC lending routed through Steakhouse-curated vaults (verified: Morpho blog). Replicated across Crypto.com, Gemini, Bitget, Bitpanda, Ledger, Trust Wallet, Safe, and World. Custody providers (Anchorage Digital, Ledger Enterprise, Taurus) are building institutional versions.

Validation followed the channel: in June 2026 the Morpho Association raised $175M co-led by Paradigm, a16z crypto, and Ribbit Capital at up to $2B valuation, with Apollo Funds, Circle Ventures, VanEck and Ledger Cathay participating (verified: Fortune, Unchained). The investor mix mirrors the B2B thesis. TVL stands at $10.8B at snapshot; Morpho reported $11B+ in deposits around the raise (time-sensitive).

New products reuse the same channel instead of building a new one: Midnight launched by tapping the existing network of 30+ vault curators (Steakhouse, Gauntlet, and others) for day-one liquidity, rather than bootstrapping fixed-rate demand from scratch. CEO Paul Frambot noted "many platforms, institutions, and partners" were already interested pre-launch; Coinbase's integration was unconfirmed at launch and went live two months later (see the December update).

## Update: December 2026

Where this section and the text above disagree, this section is newer. How each source was checked: [Appendix E](../appendix-e-claim-audit.md).

- **Coinbase did adopt Midnight.** Fixed-rate, bitcoin-backed USDC loans launched on 22 September 2026 ([The Block](https://www.theblock.co/news/defi/2026-09-22-coinbase-fixed-rate-bitcoin-loans-morpho-midnight-416050), [Morpho](https://morpho.org/blog/coinbase-launches-fixed-rate-crypto-backed-loans-powered-by-morpho-midnight)). That settles the open question above: the existing embed carried the new product two months after launch.
- **Midnight is real, small and already volatile.** DefiLlama shows it peaking at $229M on 18 November 2026 and falling to $85.5M by 29 December, about 1% of Morpho ([snapshot](../../data/snapshots/2026-12-29-defillama.csv), [DefiLlama](https://api.llama.fi/protocol/morpho-midnight)).
- **The protocol still earns nothing.** DefiLlama shows $37.8M in fees over 30 days and $0 of protocol revenue ([snapshot](../../data/snapshots/2026-12-29-defillama.csv)). As of June 2026 no fee switch was on ([Blockworks filing](https://blockworks.com/token-transparency/filing/morpho/a08ba54d-322b-4b42-afa1-d6f2ed08ee3f)). In December the Morpho Association signaled a debate on turning one on, with proceeds going to growth and not to holders ([crypto.news](https://crypto.news/morpho-protocol-fee-switch-debate/)). On-chain, Morpho Blue's fee recipient is still the zero address, so no fee can be collected ([Appendix D](../appendix-d-onchain-proof.md)).
- **It is growing in a shrinking market.** TVL rose 25% from 10 July to 29 December, from $7.0B to $8.8B, and hit a record $11.6B on 5 November ([TVL history](../../data/snapshots/2026-12-29-tvl-history.csv)). The July edition's $10.8B appears to include borrowed funds, as Aave's did.

## GTM lessons (inference)

- If incumbents own trust, build on top of them first and capture the spread.
- Turn your riskiest function (risk management) into a partner channel with aligned fees.
- The lesson is not "embed into Coinbase." It is "become low-friction infrastructure that makes major brands comfortable outsourcing the onchain layer." One flagship embed derisks the category for every subsequent enterprise buyer.
- Free infrastructure wins distribution first and leaves pricing for later. Morpho has not yet shown that its partners stay once it charges.
