# Claim-audit case studies — 2026-11-10

Measured base rates from one session of auditing forwarded claims. Reuse these numbers before
re-deriving; re-measure only the parts that are regime-dependent.

## 1. Polymarket 5m Up/Down market-maker (handle `pspspsps5`, wallet `0xb0f85baa…cef5`)

Method: profile HTML → dominant address → `data-api.polymarket.com/v2/activity` (cursor
pagination, 500/page, 201 pages = 100,500 rows, 2025-12 → now) + `v2/user-pnl` (343 daily
points) + `v2/leaderboard?user=` (returned the handle back, confirming the mapping).

Lifetime (341 days, first trade 2025-12-04):

- 2,566,344 trades; `volume_usdc` $9.42M (platform `volume` $22.8M is *shares*)
- realized market PnL **+$276.7k**; maker rebates +$28.6k; `settled_pnl` **+$305.7k**
- mean **$897/day**; the quoted "$810/day" = 276.7k ÷ 341 (realized only)
- 79% winning days, median day +$546, profit factor 6.4, max drawdown −$6.3k, worst day −$4,979
- capital-light: positions $1.1k, no idle USDC in the proxy → ~$2-3k working capital carrying
  ~$27k/day of notional

Recent 23-day slice (91,651 fills, $675k bought, 100% BUY / **zero sells**):

```
price     win%   ROI     PnL
1-5c       2.1   +6%     +$738
5-10c      7.6  +15%   +$1,893
10-15c    13.9  +18%   +$1,648
15-20c    19.8  +17%   +$1,491
20-35c   23-33  +4..11%
35-80c   mixed  negative in 5 of 10 buckets (worst -6.1%)
80-100c   98.7  +1.2%  +$4,044
```
Reconciliation: bucket attribution summed to $685,680 vs redemption records $685,726 (0.007%).

Structure: 12,471 markets, median 3 price levels and 4 fills per market (~$10/market),
both sides in only 24% of markets, zero fills inside the final 30s (orders pulled before
expiry). 37% of markets net-positive; median market −$0.76; top-10 markets = 41% of net;
6,604 markets with no payout at all costing $69k. Split: BTC +$9.4k, ETH +$1.0k, SOL −$0.1k.

Decay: monthly settled PnL Jul +62.9k, Aug +56.0k, Sep +34.6k, Oct +29.8k,
**Nov 1-10: +$275 on $889k = 0.08% of turnover while daily notional roughly doubled**.
Signature of a capacity wall, not of variance.

Why it worked at all: **maker fee 0, tick 1¢ on a ~50¢ contract (200bp), against forced
flow** — not the ladder, not a model. Why it died: the flow got crowded, not slower.

## 2. Bitcoin fee share of miner revenue (mempool.space, 1,096 days)

- fees as % of miner revenue: median **1.14%**, p90 8.6%, **today 0.43%**; single max
  **74.9%** on 2024-04-20 (halving + Runes)
- spike decay: the two largest episodes took **56-60 days** to fall back under 2× baseline
- hashrate response, 30d log changes (n=1,066): vs price **+0.09**, vs fee revenue **−0.03**,
  vs fee sats **−0.05** — at lags 0/14/30/60/90d, all ≈0. Fees pull no hash.
- current state at audit: 75,928 txs, 37.97 vMB backlog (≈38 block-equivalents), 1-2 sat/vB,
  block fees 0.77% of reward. Block space is 4M weight units ≈ 1.5-2.5 vMB, not "4 MB".

## 3. Solana vs Hyperliquid fee economics

| venue | median daily fees | note |
|---|---|---|
| Hyperliquid | **$2.31M** (24h $3.38M) | → Assistance Fund / HYPE buyback; no hashrate, no subsidy |
| Bitcoin | $0.26M | 0.77% of miner revenue |
| Solana | $0.26M (24h $0.41M) | 10.1% of validator income |

- Solana validator income: 435.0M SOL staked × 3.56% inflation × $85.71 = **$3.64M/day** from
  issuance vs $0.41M/day of fees → **fees are 10.1% of the security budget**.
- Solana priority fees at audit: median and p90 **0 mcLamports** — the congestion auction was
  clearing at zero.
- Biggest fee days: Solana **$28.9M on 2025-01-19** (retail mania, 112× median);
  Hyperliquid **$10.74M on 2025-10-10** (liquidation cascade, 4.7× median).
- HL blended fee: **7.0bp of notional** ($3.38M on $4.83B perp volume) ≈ 1.4× Binance
  futures taker.

**HL base-tier market making is structurally negative.** Live top-of-book spread (bp of mid):

```
BTC 0.54  ETH 0.47  SOL 0.23  HYPE 0.13  SUI 0.12  LTC 0.19
DOGE 0.57 XRP 0.92  AVAX 0.71 ENA 1.31   kPEPE 1.87
WLD 2.20  BNB 2.32                          maker fee 1.50bp
```
Half-spread never covers the 1.5bp maker fee on any major → nobody quotes HL at base tier;
the fee tier / rebate *is* the product for a desk, and unreachable ($50M/30d) for a solo book.

Binance USDⓈ-M tiers: Regular 0.0200/0.0500 → VIP3 0.0120/0.0320 at **$50M/30d**. The ladder
saves 0.8bp maker / 1.8bp taker while the churn to reach it costs ~$10k/month at Regular maker
— it only breaks even once the slow book already clears ~$56M/month. The free lever is paying
fees in BNB (10% off futures), which needs no volume.

## 4. Clock tests

- **Quarterly basis (BTC 261225 / 270326, hourly):** slope **+1.08 / +1.05 bp/day**,
  R² **0.938 / 0.863**, residual σ **5.0 / 5.5bp**, annualized 3.9% / 3.8%. Same slope on both
  tenors → linear in calendar time: a bond, not a distortion. Current front basis sat 0.6σ
  off its own fit — nothing to harvest.
- **Perpetual premium around funding stamps (89 stamps, 30d, 5m):** flat. Path σ across
  −2h…+4h = **0.13bp**, level **−4.14bp**. No pre-stamp ramp, no post-stamp decay. Binance
  `F = P + clamp(I−P, ±5bp)` binds at these levels, so funding is pinned at the interest floor
  and the premium is clamp-decoupled — the "stamp clock" does not exist.
- **Polymarket book vs Binance spot (510s at 1Hz):** corr(Δspot, ΔPM) = **0.54 at lag 0**,
  0.04 at ±1s; spread flat **1¢ at every horizon** (0-300s, near-money and 1-15¢ tails). The
  old "15-30s lag" note is retracted; there is no multi-second lag to harvest.

## 5. BTC perp mean reversion (60d of 1m bars, 86,402 bars)

5-minute displacement z-score (24h rolling vol, no lookahead), reversion leg in bp:

```
event            horizon    n      gross    naive t   net@4bp
down |z|>=2.0     15m     11,265   +0.56     2.40      -3.44
down |z|>=2.5     60m      7,997   +1.15     2.14      -2.85
down |z|>=3.0     60m      5,665   +1.15     1.70      -2.85
up   |z|>=3.0     60m      5,771   -0.55    -0.86      -4.55
```
Asymmetric (downside reverts, upside doesn't) — the same panic-flow edge, worth ~1bp instead of
~100bp. Fails the 2× cost gate by 3.5×, and the naive t-stats are inflated ~50× by overlapping
windows. **Simple MR in BTC perps is closed at retail/maker fee tiers.**

## 6. Latency budget (the operator's box, Bangkok — see also calibrated-signal-research)

```
HTTP RTT Binance spot / fapi ... 230 ms
HTTP RTT clob.polymarket.com .... 257 ms
HTTP RTT gamma-api .............. 721 ms (polling)
Laya decision (CPU) ............. 1,278 ms median (p90 1,672; 58s load; no batch gain)
deterministic rule .............. <1 ms
```
In a colo+WS loop the floor is ~20ms; inserting Laya makes it ~1,300ms, so the model is
**98.5% of the fast loop's latency** and a Tokyo GPU moves ~1.8% of it. Latency work comes
after the decision path is deterministic, never before.
