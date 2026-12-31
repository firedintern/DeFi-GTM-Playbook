---
protocol: ether.fi
category: Restaking / neobank
tvl_snapshot: "$3.5B (29 Dec 2026 DefiLlama; $3.1B on 10 July 2026, same method)"
gtm_archetype: Ride a trend with points
main_channels: Points economy -> consumer fintech
incentive_style: Stacked/seasonal points
---

# ether.fi: Riding the restaking trend, then becoming a money app

## The problem it solved first

ether.fi rose by attaching itself to the hottest narrative of 2023-24, EigenLayer restaking, as a liquid restaking token (LRT) issuer with a differentiator: non-custodial staking where users retain key control. Its eETH let holders farm two point systems at once (EigenLayer points + ether.fi loyalty points), which made it one of the cycle's favorite farming assets.

## How it grew

- **Points in seasons**: loyalty points scaled with ETH × time, and Season 2 raised the rate 10x for points earned after 15 March 2024 ([ether.fi docs](https://etherfi.gitbook.io/etherfi/getting-started/loyalty-points)). Each season ended in a token distribution. The mechanics were borrowed from gaming.
- **Extra points through partners**: Pendle markets for eETH let farmers loop points exposure. Partner protocols ran "points boosting" programs, which extended ether.fi's reach at their expense.
- **A ladder of products**: Stake (savings), then Liquid (automated strategy vaults), then Cash (spending), modeled on what a bank offers.

## Where its users come from, and the move into cards

At first, users came from the EigenLayer points economy and DeFi integrations. Then ether.fi moved to **consumer fintech rails**. The "Cash" card was announced in September 2024 and lets people borrow against yield-bearing collateral to spend, instead of selling it ([Cointelegraph](https://cointelegraph.com/news/ether-fi-crypto-native-credit-card-zk-rollup-scroll)). In spring 2025 ether.fi reframed itself as a neobank and began offering the card in some U.S. states ([The Paypers](https://thepaypers.com/crypto-web3-and-cbdc/news/etherfi-to-become-a-neobank)). Be careful with volume figures: a widely repeated $10M+/day figure has no source we could find. The tracked figure was about $1.7M a day in January 2026 ([PaymentScan](https://paymentscan.xyz/cards/etherfi)), and has grown since (see the December update).

The pivot goes after everyday banking customers instead of a shrinking pool of restaking TVL. ether.fi wanted to turn mercenary farmers into daily fintech customers while its position was still strong.

## Update: December 2026

Where the two disagree, trust this section over the text above. [Appendix E](../appendix-e-claim-audit.md) shows how each source was checked.

- **People use the card.** PaymentScan shows $149M of card volume in November 2026, about $5M a day, up from about $54M in January ([PaymentScan](https://paymentscan.xyz/cards/etherfi)). The July correction held for early 2026 and no longer does.
- **Card profit is not proven.** DefiLlama tracks $16.2M of revenue over the past year from Cash and $7.6M from Stake ([snapshot](../../data/snapshots/2026-12-29-defillama.csv)). But the Cash figure is an estimate: DefiLlama multiplies card spending by a flat 1.38% ([method](https://api.llama.fi/summary/fees/etherfi-cash-liquid?dataType=dailyRevenue)) and does not subtract cashback. BlockPinned measured the card at around breakeven after cashback in October ([BlockPinned](https://terminal.blockpinned.com/en/ethfi/)). The second act has won users. Whether it makes money is open.
- **TVL is $3.5B across all products**, up 12% since 10 July and 73% below the August 2025 peak ([TVL history](../../data/snapshots/2026-12-29-tvl-history.csv)).
- **Cash moved to OP Mainnet.** The move from Scroll was announced in February 2026 ([Yahoo Finance](https://finance.yahoo.com/news/ether-fi-moves-crypto-card-171000238.html)) and live in April with 70,000 active cards, 300,000 accounts and $220M in TVL ([Optimism](https://optimism.io/blog/ether.fi-is-live-on-op-mainnet)).
- **The app now sells more than a card.** The August 2026 release added tokenized stocks and metals through xStocks, and loans against a portfolio through Aave at about 4%. Stocks are not available in the U.S. The CEO put the card at about 500,000 users and 150,000 cards ([The Block](https://www.theblock.co/news/defi/2026-08-13-ether-fi-adds-tokenized-stocks-metals-and-aave-powered-portfolio-loans-in-latest-neobank-expansion-411704)).
- **Token holders have not shared in it.** Holder revenue reportedly fell from $2.95M in November 2025 to zero by May 2026 ([KuCoin](https://www.kucoin.com/news/flash/ether-fi-posts-3-8m-monthly-revenue-as-ethfi-holders-see-no-payouts)). Buybacks restarted in September, but purchased tokens fund user cashback ([BlockPinned](https://terminal.blockpinned.com/en/ethfi/)).

## What to learn from it (our view)

- Join a rising narrative early and run better incentives than anyone else, but remember that you are renting the category's growth, not owning it.
- Stacked points (yours plus the platform beneath you) outcompete single-layer rewards.
- Yield protocols should aim to be something people use every day. Spending products turn TVL into retention.
- The second act has to earn revenue, not attention. ether.fi's card has real daily use, though its profit after cashback is unproven. [EigenCloud](eigencloud.md)'s platform brought in almost nothing and is being wound down.
