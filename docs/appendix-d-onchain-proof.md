# Appendix D: Onchain Proof

Some claims in this playbook do not need a news source. You can read them from Ethereum yourself. This page lists those checks and their latest results.

## Run it yourself

You need Python 3 and nothing else.

```bash
python3 scripts/verify_onchain.py
```

Every check in a run reads the same finalized block, so two people using the same block number get the same answers. To repeat a published run, pass its block number (older blocks need an archive node):

```bash
python3 scripts/verify_onchain.py --block BLOCK_NUMBER --rpc YOUR_RPC_URL
```

## Latest results

<!-- ONCHAIN:START -->
Block [26738881](https://etherscan.io/block/26738881), 2026-12-29 22:14 UTC.

| Check | Result | Contract | Used in |
|---|---|---|---|
| Aave V3 Ethereum Core: WETH reserve deficit (bad debt recorded by the pool). Ethereum Core only. The Arbitrum deficit needs an Arbitrum RPC. | 52,964 WETH | [`0x87870B…`](https://etherscan.io/address/0x87870Bca3F3fD6335C3F4ce8392D69350B4fA4E2) `getReserveDeficit(address)` | [aave](protocols/aave.md) |
| GHO total supply (Ethereum). Gross ERC-20 supply. DefiLlama counts about 267M as circulating. | 710,000,000 GHO | [`0x40D16F…`](https://etherscan.io/address/0x40D16FC0246aD3160Ccc09B8D0D3A2cD28aE6C2f) `totalSupply()` | [aave](protocols/aave.md) |
| ETH pooled in Lido (stETH backing). | 9,618,294 ETH | [`0xae7ab9…`](https://etherscan.io/address/0xae7ab96520DE3A18E5e111B5EaAb095312D7fE84) `getTotalPooledEther()` | [lido](protocols/lido.md) |
| Morpho Blue: protocol fee recipient. The zero address means no fee recipient has been set, so no protocol fee can be collected. | `0x0000000000000000000000000000000000000000` | [`0xBBBBBb…`](https://etherscan.io/address/0xBBBBBbbBBb9cC5e90e3b3Af64bdAF62C37EEFFCb) `feeRecipient()` | [morpho](protocols/morpho.md) |
| USDS total supply (Ethereum). | 4,755,411,170 USDS | [`0xdC035D…`](https://etherscan.io/address/0xdC035D45d973E3EC169d2276DDab16f1e407384F) `totalSupply()` | [sky-maker](protocols/sky-maker.md) |
| DAI total supply (Ethereum). | 4,293,192,737 DAI | [`0x6B1754…`](https://etherscan.io/address/0x6B175474E89094C44Da98b954EedeAC495271d0F) `totalSupply()` | [sky-maker](protocols/sky-maker.md) |
| USDS held in sUSDS (Ethereum). | 3,376,667,507 USDS | [`0xa3931d…`](https://etherscan.io/address/0xa3931d71877C0E7a3148CB7Eb4463524FEc27fbD) `totalAssets()` | [sky-maker](protocols/sky-maker.md) |
| USDe total supply (Ethereum). | 5,076,889,491 USDe | [`0x4c9EDD…`](https://etherscan.io/address/0x4c9EDD5852cd905f086C759E8383e09bff1E68B3) `totalSupply()` | [ethena](protocols/ethena.md) |
| USDe staked in sUSDe. | 792,303,614 USDe | [`0x9D39A5…`](https://etherscan.io/address/0x9D39A5DE30e57443BfF2A8307A4256c8797A3497) `totalAssets()` | [ethena](protocols/ethena.md) |
| syrupUSDC pool total assets (Ethereum). | 641,238,871 USDC | [`0x80ac24…`](https://etherscan.io/address/0x80ac24aA929eaF5013f6436cdA2a7ba190f5Cc0b) `totalAssets()` | [maple-finance](protocols/maple-finance.md) |
| OUSG token supply (Ethereum). Tokens, not dollars. Multiply by the OUSG price for value. | 944,074 OUSG | [`0x1B19C1…`](https://etherscan.io/address/0x1B19C19393e2d034D8Ff31ff34c81252FcBbee92) `totalSupply()` | [ondo-finance](protocols/ondo-finance.md) |
| USDY token supply (Ethereum). One of several chains. | 1,087,802,814 USDY | [`0x96F6eF…`](https://etherscan.io/address/0x96F6eF951840721AdBF46Ac996b59E0235CB985C) `totalSupply()` | [ondo-finance](protocols/ondo-finance.md) |
| eETH total supply (Ethereum). | 2,341,849 eETH | [`0x35fA16…`](https://etherscan.io/address/0x35fA164735182de50811E8e2E824cFb9B6118ac2) `totalSupply()` | [etherfi](protocols/etherfi.md) |
| UNI held at the burn address. Includes the one-time 100M UNI treasury burn. | 116,425,735 UNI | [`0x1f9840…`](https://etherscan.io/address/0x1f9840a85d5aF5bf1D1762F925BDADdC4201F984) `balanceOf(address)` | [uniswap](protocols/uniswap.md) |
| Uniswap TokenJar: only address allowed to release fees. Should equal the Firepit, 0x0D5Cd355e2aBEB8fb1552F56c965B867346d6721. | `0x0d5cd355e2abeb8fb1552f56c965b867346d6721` | [`0xf38521…`](https://etherscan.io/address/0xf38521f130fcCF29dB1961597bc5d2B60F995f85) `releaser()` | [uniswap](protocols/uniswap.md) |
| crvUSD total supply (Ethereum). Gross ERC-20 supply, most of it pre-minted to Curve contracts. Circulating supply is far lower. | 2,018,478,273 crvUSD | [`0xf939E0…`](https://etherscan.io/address/0xf939E0A03FB07F59A73314E73794Be0E57ac1b4E) `totalSupply()` | [curve](protocols/curve.md) |
| veCRV total voting power. | 770,791,696 veCRV | [`0x5f3b5D…`](https://etherscan.io/address/0x5f3b5DfEb7B28CDbD7FAba78963EE202a494e2A2) `totalSupply()` | [curve](protocols/curve.md) |
| veCRV held by Convex. | 423,063,262 veCRV | [`0x5f3b5D…`](https://etherscan.io/address/0x5f3b5DfEb7B28CDbD7FAba78963EE202a494e2A2) `balanceOf(address)` | [curve](protocols/curve.md) |
| sPENDLE total supply. | 27,588,779 sPENDLE | [`0x999999…`](https://etherscan.io/address/0x999999999991E178D52Cd95AFd4b00d066664144) `totalSupply()` | [pendle](protocols/pendle.md) |
| Convex share of all veCRV. | 54.9% | derived from the rows above | [curve](protocols/curve.md) |
| Share of Ethereum USDS sitting in sUSDS. | 71.0% | derived from the rows above | [sky-maker](protocols/sky-maker.md) |
<!-- ONCHAIN:END -->

## Hyperliquid

Hyperliquid runs its own chain, so these checks use its public API instead of an Ethereum contract. Run them with:

```bash
python3 scripts/verify_hyperliquid.py
```

The API only returns the current state, so a later run will not match this table. You are also trusting Hyperliquid's own server unless you run a node. Used in the [Hyperliquid case study](protocols/hyperliquid.md).

<!-- HYPERLIQUID:START -->
Read at 2026-12-29 22:42 UTC.

| Check | Result | API request |
|---|---|---|
| Open interest, core markets | $6.56B | `metaAndAssetCtxs` |
| Open interest, builder-deployed (HIP-3) markets | $4.61B | `metaAndAssetCtxs` for each exchange in `perpDexs` |
| HIP-3 share of open interest | 41.3% | derived |
| HIP-3 share of 24h volume | 31.1% | derived |
| Largest HIP-3 exchange (`xyz`), share of HIP-3 open interest | 98.2% | derived |
| HYPE held by the Assistance Fund | 50,621,865 HYPE | `spotClearinghouseState` |
| What the fund paid for it | $1.55B | `spotClearinghouseState`, `entryNtl` |
| HYPE credited to users at genesis | 270,937,789 HYPE to 94,019 addresses | `tokenDetails`, leaving out four non-user balances |
| Validators | 27 active of 35 | `validatorSummaries` |
| Stake on the 5 Hyper Foundation validators | 47.6% | `validatorSummaries` |
| Stake on the ten largest validators | 76.4% | `validatorSummaries` |
| HLP vault value | $140.1M | `vaultDetails` |
| HLP all-time profit | $142.0M | `vaultDetails` |
<!-- HYPERLIQUID:END -->

## What this does and does not prove

- It proves a number stored in a contract at a given block: a supply, a balance, a setting.
- It does not prove dollar TVL, which also needs prices, or why something happened.
- The contract checks cover Ethereum mainnet only. Supply on other chains is not included.
- Contract addresses come from the protocol's own repositories where possible, or from DefiLlama's adapters. Each source is recorded in [checks.json](../data/onchain/checks.json).

## Add a check

Add an entry to [data/onchain/checks.json](../data/onchain/checks.json): the contract, the function, its 4-byte selector (`cast sig "totalSupply()"` prints it), and a link showing where the address came from. Then run the script with `--write`, which saves the results and refreshes the table above.

## Proofs still wanted

These claims could be proven onchain but have no verified transaction or contract here yet. Good first contributions:

| Claim | What would prove it |
|---|---|
| Aave's ~29,835 WETH shortfall on Arbitrum | `getReserveDeficit` on the Aave V3 Arbitrum pool |
| The KelpDAO bridge exploit, 18 April 2026 | The bridge transaction hash |
| 100M UNI treasury burn, 28 December 2025 | The burn transaction hash |
| UNI airdrop reached 251,534 addresses | Claim events on the Uniswap merkle distributor |
| JST burned: 1.88B | JST balance of the burn address on Tron |
| First SKY burn: 2.86M, 13 September 2026 | The burn transaction hash |
| Convex started locking CRV in May 2021 | The first Convex lock on the veCRV contract |
| Wallets under $100K hold 0.6% of sUSDS directly | A public query with its wallet definition |
