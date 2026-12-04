# L2 cost decomposition and post-fill drift (measured 2026-11-10)

Base WETH/USDC 0.05% (`0xd0b53D9277642d899DF5C87A3966A349A798F224`), 80 real swap
receipts over 5,000 blocks, Binance ETHUSDT as the CEX reference. Use these as base
rates instead of re-deriving the fee story from a blog post.

## 1. Where an L2 transaction's cost actually goes

```
gas units             p50 144,835        p90 1,009,357   (multi-hop routers)
base fee              p50 0.01254 gwei
priority tip          p50 0.0693 gwei    p90 1.3491   max 384.7
tip / base fee        p50 5.5x
L1 data fee (blob)    p50 $0.000002      = 0.000% of total cost
total per swap        p50 $0.0367        p90 $0.544   max $261.8
```

**Two mechanisms, cleanly separated — this is the reusable decomposition:**

- **Batching kills the fixed cost.** The L1 data component is two micro-dollars per swap,
  one blob amortised across thousands of txs. Inclusion at the data layer is not scarce,
  so there is nothing to bid for there.
- **The auction prices the alpha.** Everything left is the priority tip, and it behaves
  like a first-price auction: 5.5× base fee at the median, and a tail at 384 gwei (~$260
  of gas on one swap) — a searcher paying away a gap he found. Batching and MEV auctions
  do not compete; they partition.

At $10k notional the whole on-chain leg is **0.04bp**; at $1k it is 0.37bp. The chain is
never the cost centre — the CEX hedge is (1.5bp maker HL / 5bp taker Binance).

## 2. Does the CEX follow an on-chain fill? (settle-after test)

1,329 fills over 7,990 s of Base chain joined to Binance 1s mids; drift measured from the
fill-block mid, signed by the fill's direction:

```
              n     +2s    +5s   +15s   +30s   +60s  +120s  +300s  +600s
all       1329   +0.01  +0.01  +0.07  +0.01  -0.08  -0.31  -0.94  +0.46
>= $1k     273   +0.57  +0.75  +0.93  +0.37  +0.74  -0.04  -0.93  -6.86
                   t=7.9  t=6.1  t=4.1  t=1.1  t=1.8
```

Dislocation visible at the fill: 5.6bp median; the CEX closes **2% by +2s, 14% by +15s**,
then drifts the wrong way.

- **As execution architecture: confirmed.** Settling the hedge on the CEX after the fill
  costs 0.6–0.9bp over 15 s, ~1bp at a minute. No race to lose, no colocation needed. The
  hedge does not wait for L1 finality: the position is known at L2 inclusion (0.19 s
  blocks), and the CEX never sees the blob.
- **As alpha: refuted.** ~1bp of follow-through against an 11bp round trip. The pool
  repairs its own dislocation (the one-block colo race), not the CEX.

**The gate that makes the alpha test meaningful:** `fill_usd / CEX_L1_depth_usd >= 0.05`.
Today's sample peaked at $10,000 fills against ~$1–3M Binance depth = 0.005, i.e. 100×
too small to transmit. Any "CEX follows the block" claim measured on sub-$100k fills is
vacuous — say so instead of quoting the null.

## 3. Terminology that matters before answering

"Block fill" in an L2/L3 conversation means **rollup batching** (many txs rolled into one
big batch, L1 data cost amortised), not an MEV/PBS auction for inclusion, and not a
privately negotiated block trade. Ask which one before building a metric — two
interpretations in a row were resolved only after the user said "you act like you don't
know how L2/L3 works". The measurements differ completely.

## 4. Data-collection notes

Public Base RPCs (`mainnet.base.org`, `base-rpc.publicnode.com`) return **403 without a
browser-ish `User-Agent`** and **413 for `eth_getLogs` ranges much over 100 blocks**; 100
blocks per call with ~0.3 s pacing and 4 retries works. Base block time measured **0.19 s**
(900 blocks spanned 172 s), so "last 5,000 blocks" is only ~16 minutes of tape. Swap event
topic: `0xc42079f94a6350d7e6235f29174924f928cc2ac818eb64fed8004e115fbcca67`; amounts are
pool-balance deltas, `token0=WETH` on this pool, so `price = (sqrtPriceX96/2^96)^2 * 1e12`.
`fee(USD) = gasUsed * effectiveGasPrice + l1Fee`, with `l1Fee` present on OP-stack receipts.
