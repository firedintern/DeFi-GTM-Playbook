---
protocol: Hyperliquid
category: Perpetuals exchange on its own chain
tvl_snapshot: "$7.07B (29 Dec 2026 DefiLlama; $5.89B on 10 July 2026, same method). Mostly trader collateral"
gtm_archetype: Own exchange, opened to partners
main_channels: Own front end; wallets via builder codes; HIP-3 market deployers
incentive_style: Points then one large airdrop; fees buy back HYPE
---

# Hyperliquid: The exchange that launched without investors, then opened up to partners

Added in the December 2026 edition. Sources are linked inline, and [Appendix E](../appendix-e-claim-audit.md) records which ones were opened. Chain figures are from [Appendix D](../appendix-d-onchain-proof.md#hyperliquid) and can be re-run with one command.

## The problem it solved first

Traders wanted the speed of a centralized exchange without handing over custody. Hyperliquid built a blockchain around one application to give them that: a fully onchain order book for perpetual futures.

The team were market makers first. They ran proprietary crypto trading from 2020, moved into DeFi in mid-2022, and found the existing venues slow and badly designed ([docs](https://hyperliquid.gitbook.io/hyperliquid-docs/about-hyperliquid/core-contributors)). So they built the exchange they had wanted as traders.

They also took no outside money. The docs state that Hyperliquid Labs is self-funded. That became a selling point, because with no investors to pay, the token could go to users.

## How it grew

- **Points for a year, then one large airdrop.** Points ran from 1 November 2023 to 1 May 2024 at 1M a week, then from 29 May to November 2024 at 700K a week. Affiliates earned one point for every four their referrals earned ([docs](https://hyperliquid.gitbook.io/hyperliquid-docs/points)). HYPE launched on 29 November 2024.
- **The airdrop was smaller than usually quoted.** The announced figure was 31% of supply ([Eco](https://eco.com/support/en/articles/15039718-hyperliquid-airdrop-hype-genesis-facts-and-season-2-status)). The chain's own genesis record shows 270.9M HYPE, or 27.1%, going to 94,019 addresses. The missing 39M appears to sit in the future-emissions balance, which is larger than announced by the same amount.
- **A house vault provided the first liquidity.** Anyone can deposit in HLP, which makes markets, takes over liquidations and earns part of the fees ([docs](https://hyperliquid.gitbook.io/hyperliquid-docs/hypercore/vaults/protocol-vaults)). New markets had liquidity without paying outside market makers. HLP holds $140M today, down from a $610M peak in August 2025, with $142M of all-time profit ([Appendix D](../appendix-d-onchain-proof.md#hyperliquid)).
- **Fees buy the token by rule.** Trading fees go to HLP, market deployers and the Assistance Fund. The fund converts its share to HYPE automatically and the docs count that HYPE as burned ([docs](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/fees)). It holds 50.6M HYPE that cost $1.55B ([Appendix D](../appendix-d-onchain-proof.md#hyperliquid)).

## Where its users come from: its own app, then other people's

Hyperliquid opened its exchange to outside partners in three steps, and other protocols could copy them.

1. **Builder codes (rent the front end).** Any app can route orders to Hyperliquid and add its own fee, up to 0.1% on perps and 1% on spot ([docs](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/builder-codes)). Wallets became a sales force paid by their own users. By July 2026, 1,411 codes had reportedly earned $90.7M, with Phantom first at about $23.6M ([HyperTracker](https://coinmarketman.com/blog/90m-split-1-411-ways-hyperliquids-builder-code-leaderboard--en/)).
2. **HIP-3 (rent the listing desk).** Anyone who stakes 500,000 HYPE can open a perp exchange on the same engine, choose the markets and keep up to half the fees ([docs](https://hyperliquid.gitbook.io/hyperliquid-docs/hyperliquid-improvement-proposals-hips/hip-3-builder-deployed-perpetuals)). At today's price that stake is worth about $32M. Validators can slash it.
3. **Aligned stablecoins (rent the dollar balances).** An issuer that wants aligned status shares about 90% of its reserve income on Hyperliquid balances with the protocol ([docs](https://hyperliquid.gitbook.io/hyperliquid-docs/hypercore/aligned-quote-assets)). The first version, USDH, was awarded by validator vote in September 2025, and critics said the process favored the winner ([Cointelegraph](https://cointelegraph.com/news/hyperliquid-stablecoin-goes-live-after-fierce-bidding-issuance-rights)). In May 2026 Coinbase took over the role with USDC, and USDH is being retired ([The Block](https://www.theblock.co/post/401233/coinbase-hyperliquid-official-deployer-usdc)).

HIP-3 changed the exchange. It went from about 2% of volume at the start of 2026 to around half in July, mostly from stock, index and commodity perps ([The Block](https://www.theblock.co/news/defi/2026-07-13-hyperliquid-hip-3-markets-surge-50-perp-volume-onchain-stock-trading-grows-408064)). On 29 December it was 31% of 24-hour volume and 41% of open interest ([Appendix D](../appendix-d-onchain-proof.md#hyperliquid)).

```
   Deep order book + HLP liquidity
        |
        v
   Traders pay fees --> fund buys HYPE --> HYPE is worth staking
        ^                                        |
        |                                        v
   More users and markets <-- wallets (builder codes)
                              deployers (HIP-3, staked HYPE)
```

## Where it stands in December 2026

- **The business is large.** DefiLlama shows [$112M of fees and $84.5M of revenue](https://api.llama.fi/summary/fees/hyperliquid?dataType=dailyRevenue) over 30 days, and $736M of revenue over a year. The first week of December set a record at $39M of fees ([Cointelegraph](https://cointelegraph.com/news/hyperliquid-fees-record-hype-price-decline)), so the 30-day figure is flattered by one volatile week.
- **TVL is the wrong scoreboard.** The $7.07B is mostly trader collateral, not deposits seeking yield. Do not rank it against Aave or Lido. Use open interest and fees.
- **"Permissionless" listing has produced one winner.** A single deployer, trade[XYZ], holds 98% of HIP-3 open interest ([Appendix D](../appendix-d-onchain-proof.md#hyperliquid)). Most of the other exchanges show none.
- **Prediction markets are the newest product.** HIP-4 launched on 2 May 2026 with daily bitcoin contracts and no fee to open a position ([GNcrypto](https://www.gncrypto.news/news/hyperliquid-hip-4-outcome-markets-mainnet/)). Outside builders have been able to list markets from approved templates since the end of August. They stake 500,000 HYPE for at least six months and can lose it for badly run markets ([Hyperliquid Guide](https://hyperliquidguide.com/ecosystem/hip-4-permissionless-deployment), [The Block](https://www.theblock.co/post/408875/hyperliquid-hip-4-permissionless-deployment)). Hyperliquid's API listed five deployers at the end of December.
- **Wall Street can buy the token.** U.S. spot HYPE ETFs from 21Shares, Bitwise and Grayscale took in about $277M net between May and 23 December 2026 ([Startup Fortune](https://startupfortune.com/hyperliquids-hype-holds-near-66-as-etf-inflows-run-six-sessions-straight/)). That widens who holds HYPE, not who trades on the exchange.
- **The validators can overrule the market, and the foundation is close to half of them.** In March 2025 a trader forced HLP into a losing JELLY position. Validators voted to delist the token ([The Block](https://www.theblock.co/post/348314/hyperliquid-delists-jellyjelly-memecoin-amid-whale-manipulation-fiasco)), and the market was closed at $0.0095, a price that favored HLP ([Cointelegraph](https://cointelegraph.com/news/timeline-jelly-token-exploit-hyperliquid)). Users who were not flagged were promised refunds. Today five Hyper Foundation validators hold 47.6% of stake ([Appendix D](../appendix-d-onchain-proof.md#hyperliquid)), and more than a third is enough to block consensus.
- **U.S. access is the open bet, and it just got harder.** The main venue is closed to U.S. users. Two regulated routes are pending: Kraken's parent through Bitnomial ([The Block](https://www.theblock.co/news/markets/2026-08-31-hyperliquid-eyes-us-entry-kraken-parent-payward-perpetual-futures-deal-bloomberg-413129)), and NYSE owner ICE with trade[XYZ] ([The Block](https://www.theblock.co/news/business/2026-10-29-ice-tradexyz-hyperliquid-perpetual-futures-us-432132)). On 29 December a federal judge stayed the CFTC's approval of single-stock perps at other exchanges ([The Block](https://www.theblock.co/news/regulation/2026-12-29-judge-halts-cftc-approval-single-stock-perpetual-futures-says-agency-acted-unlawfully-458004)). The ruling does not name Hyperliquid's own venue, but it hits the product behind HIP-3's growth.

**Still open**

- DefiLlama shows trade[XYZ] open interest at about half of what Hyperliquid's API gives ($2.3B against $4.5B). The reason was not found.
- Current market share. Against centralized exchanges, The Block put it at a record 6.63% of monthly perp volume in May 2026 ([The Block](https://www.theblock.co/post/403384/hyperliquid-record-share-global-perps-market-hip-3-tops-62-billion-monthly-volume)). For onchain perps alone, published 2026 figures range from 44% to over 70%, so none is quoted here as fact.
- How much volume arrives through third-party front ends.

## What to learn from it (our view)

- Win on product first, then open the platform. Builder codes and HIP-3 worked because there was already an order book worth plugging into.
- Pay distributors from the flow they bring. Builder codes cost the protocol nothing up front and end when the volume does.
- Skipping investors is a distribution strategy if the tokens go to users instead. It only works for a team that can fund itself.
- Make partners stake to list. It filters out spam and creates token demand, but a $32M ticket also limits the field, and one deployer took nearly all of it.
- Once you hold the balances, you can charge for them. Hyperliquid turned idle USDC into a bidding war between issuers.
- Emergency powers become part of your brand. The JELLY vote protected the vault and gave every critic a permanent example.
