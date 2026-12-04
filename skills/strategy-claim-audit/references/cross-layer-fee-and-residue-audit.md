# Auditing cross-layer / fee-market claims (method + base rates, 2026-11-10)

Companion to `l2-cost-and-post-fill-drift.md` (the raw measurements). This file is the
*audit method* for the "frictions and residue across L1/L2/L3/CEX" family of essays,
which is the type the operator forwards most often.

## The claim chain, and where each link breaks

A cross-layer alpha claim almost always has this shape:

```
fragmentation → arbs compress the spread → down to their gas-cost floor →
residue below the floor is left for nimble players
```

Kill it in this order, because each link is cheap to measure and the third is the one
that fails:

1. **Is there a measurable lag?** Measured: CEX↔DEX lead-lag 0.38 at lag 0, 0.21 at
   +1 sample; Polymarket vs spot corr 0.54 at lag 0, **0.04 at ±1 s**. There is no
   seconds-band lag to front-run. Quote the 0.04 — a null is the deliverable.
2. **What is the round-trip cost?** 10–12bp (fees + slippage + bridge), not gas.
3. **Is gas the floor?** No: gas per arb round trip is **$0.0020 Base, $0.0003 OP,
   $0.0064 Arbitrum** — 1/500th of the round trip. So "arbitraged down to the gas floor"
   describes a floor ~500× below where the market actually clears.
4. **What does the gap distribution look like?** Base: median **+0.67bp**, sd 2.39,
   `|gap| > 5bp` in **0.0%** of 534 samples (Arbitrum 3.4%). The pool reprices in 37% of
   intervals with a median move of 0.19bp — it is *deadbanded* to ±5bp by ordinary
   swappers, not lagging.
5. **Who is on the other side of the residue?** If the answer is "informed flow that just
   moved the pool", the nimble player is the fill, not the capturer. Passive test of
   exactly that posture: −2.57% net over 115 windows; 5–20¢ PM wing 57 fills, zero winners.

## The fee-market side (Bitcoin claims)

Live, last 362 days (`api.blockchain.info/charts/{miners-revenue,transaction-fees,hash-rate,market-price}`;
note the chart slug is `transaction-fees`, hyphenated — `transactionfees` 404s):

```
total fees/day           p50 $0.206M   p90 $0.280M   max $0.575M
fee share of revenue     p50 0.57%   p90 0.79%   p99 1.19%   max 1.44%   latest 0.71%
subsidy share            99.43%
corr(fees, hashrate)     lag0 -0.025 | fees lead 30d +0.209 | 90d +0.108
block size               p50 1,648 kB  max 1,849 kB  (protocol limit is 4M *weight*, not 4 MB)
mempool                  66,667 txs, 33.4 vMB, 1-4 sat/vB  (no congestion)
```

Event study kills "fees → hashrate → security" cleanly: the five highest-fee days over the
last year were followed by hashrate changes of **−22.1%, +8.3%, +6.4%, −3.0%, −5.4%** at
+30d, against an all-days median of −0.3%. Hashrate follows price and hardware cycles.
Also note the trend: fee share was 1.14% median over the 1,096-day sample and **0.57% over
the last 362 days** — the security-budget-from-fees thesis is getting *worse* post-halving,
not better, so an essay citing it is citing a deteriorating series.

## The final filter, worth stating every time

After the four gates, ask one question: **does the claim name a counterparty who is
obliged to trade, or does it name a friction that a bot with a lower cost of capital
already closed?** Obliged counterparties: resolution, expiry, funding stamps that actually
bind, withdrawal halts, index/ETF rebalances, mandate-driven rolls. Frictions already
closed: cross-venue spreads inside the fee floor, sub-tick dislocations, anything where
the "edge" requires being the resting side against informed flow.

## Decomposition that survives scrutiny (use as the template)

When a claim involves on-chain execution cost, separate the **batched** component from the
**auctioned** component — they are set by different mechanisms and only one is scarce:

```
L1 data (blob, amortised over thousands of txs)   $0.000002 per swap   -> not scarce
priority tip (first-price auction for ordering)   p50 0.0693 gwei, 5.5x base fee, tail 384 gwei
CEX hedge (fee schedule)                          1.5bp maker / 5bp taker
settle drift (measured)                           0.6-0.9bp over 15s
```

A claim that conflates these ("fees are high because of MEV" or "MEV is dead because fees
are cheap") is answered by splitting them, not by picking a side.
