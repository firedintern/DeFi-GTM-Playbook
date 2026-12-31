# Contributing

This project is an open-source playbook on DeFi go-to-market and growth strategy. Contributions are welcome: corrections to existing case studies, updates as protocols evolve, and new protocol write-ups.

## Ways to contribute

- **Correct a claim.** If a fact is wrong, outdated, or the source doesn't support it, open a PR with the fix and cite your source.
- **Verify a claim.** The easiest way to start. See [below](#verify-a-claim).
- **Refresh a metric.** TVL, revenue, and user-count figures are point-in-time snapshots and will drift. PRs that update a metric should note the new snapshot date and source.
- **Check for launches.** When you refresh a case study, also search for new products, apps, partnerships and investors since the last edition, and look for rows in the [data snapshot](data/snapshots/) that the case study never mentions. Updating old numbers is not enough.
- **Add a case study.** Propose a new protocol using the structure below. Explain in the PR description why it adds a distinct GTM pattern not already covered (see the [side-by-side table](docs/15-synthesis.md#how-each-protocol-grew-side-by-side)). This project would rather cover more patterns than more protocols.
- **Extend the synthesis.** If a new cross-protocol pattern emerges from the case studies, propose an addition to [docs/15-synthesis.md](docs/15-synthesis.md).

## Verify a claim

1. Pick a row marked **Search** or an open question in the [claim audit](docs/appendix-e-claim-audit.md), or any linked claim in a case study.
2. Open the source and check that it supports the number, the date and the wording.
3. Open a PR. If it holds, change the evidence label to **Opened**. If it does not, fix the claim and add a row under Corrections.

If a contract can settle it, add an [onchain check](docs/appendix-d-onchain-proof.md#add-a-check) instead. That beats any article.

If a claim is about a past TVL, supply or revenue figure, `python3 scripts/check_history.py` shows how to read it from DefiLlama's free API.

## Style

- Write "onchain" and "offchain", with no hyphen.
- Write like a person, titles included: plain words in sentence case. Cut run-ups ("the key point is"), "not X but Y" when nobody claimed X, and closing lines that repeat the paragraph.
- No em dashes or en dashes. Use a comma, a colon or a new sentence, and a plain hyphen in ranges (2020-21).
- The PDF is built from `docs/` on every deploy. To preview it, run `pip install markdown-it-py==3.0.0 pypdf==6.21.4` and `python3 scripts/build_pdf.py`.

## How to cite

- Put the link right after the claim, not in a list at the end.
- Give every number an as-of date.
- Link the original (protocol post, governance vote, court filing, contract) over coverage of it.
- If sources disagree, show both figures and say so. Do not pick one quietly.
- Do not cite a page that got the claim from this playbook.
- For TVL, name the DefiLlama product and say what is included.
- Say which measure you mean: TVL, deposits or AUM; fees, revenue or holder revenue. See [reading the numbers](docs/appendix-b-glossary.md#b7-reading-the-numbers).

## Say how sure you are

Every claim in this playbook should be classifiable into one of three confidence levels (see the [README](README.md#how-we-work-and-how-to-read-the-claims) for the full explanation):

1. **Verified facts**: corroborated by a primary source (protocol blog/announcement) or multiple independent reports. Name the source inline for load-bearing claims.
2. **Time-sensitive metrics**: TVL, supply, revenue, user counts. Mark these explicitly as time-sensitive and state the snapshot date.
3. **Analytical inference**: your interpretation of why something worked. Keep this in "What to learn from it (our view)" sections, clearly separated from facts. If a figure only traces back to a secondary/explainer-grade summary, mark it "reported."

Do not blend these tiers in the same sentence without signaling which one you're in.

## Case study structure

Each protocol file lives in `docs/protocols/<slug>.md` with this frontmatter:

```yaml
---
protocol: <Name>
category: <one of: Lending, Liquid staking, Lending infra, Stablecoin (CDP),
           Capital allocator, Restaking, Synthetic dollar, Institutional credit,
           RWA / treasuries, Restaking / neobank, DEX, or a new category>
tvl_snapshot: "$X.XB (Month Year DeFiLlama)"
gtm_archetype: <short label, e.g. "Built into other apps">
main_channels: <short list>
incentive_style: <short label>
---
```

Followed by these sections:

- **The problem it solved first**: what users needed that nobody else gave them.
- **How it grew**: the specific tactics that worked, as a bulleted list.
- **Where its users come from**: where users/liquidity actually come from today.
- **Where it stands** (optional but encouraged; put the month in the title): what the protocol is doing now, including what isn't working.
- **What to learn from it (our view)**: 2-4 bullets of argued judgment, clearly marked as inference.

After adding a case study, update:
- [docs/01-market-snapshot.md](docs/01-market-snapshot.md) (add a row to the table)
- [docs/15-synthesis.md](docs/15-synthesis.md) (add a row to the side-by-side table, and reference the new protocol in relevant pattern bullets if applicable)
- [README.md](README.md) (add a link under Case studies)

## Which sources to use

Prefer protocol-primary sources (blog posts, governance forums, official docs) and named outlets (The Block, CoinDesk, Fortune, Blockworks) over aggregator/explainer summaries. If a claim's only source is an explainer-grade summary, mark it "reported" rather than stating it plainly. Link sources inline, next to the claim.

## Style

- Sticking to the confidence tiers matters more than anything else here. It is what makes the playbook trustworthy.
- Prefer specific, falsifiable claims ("stkAAVE rewards flipped Aave past Compound to #1 in lending, April 2021") over vague ones ("Aave grew a lot").
- End each case study with 2-4 lessons that apply to other protocols. They are what readers want when they come from the [builder's guide](docs/17-builders-guide.md).
