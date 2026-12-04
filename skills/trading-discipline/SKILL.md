---
title: Trading Discipline (Meta)
name: trading-discipline
description: Core trading discipline principles — don't overtrade, manage positions properly, don't make impulsive trades.
---

# Trading Discipline

Three rules. Everything else derives from them.

## 1. Don't Overtrade

Every trade has a cost — spread, slippage, attention, emotional bandwidth. If you wouldn't explain the thesis to someone else in one sentence, don't take the trade.

Signs you're overtrading:
- Entering because you're bored, not because there's edge
- Opening positions to "make back" a loss
- Running multiple strategies in the same direction without portfolio-level sizing

## 2. Manage Positions Properly

An open position is a liability. Manage it like one.

- SL and TP set at entry, not after price moves against you
- **Pre-review verification:** Before any session analysis or position report, check all open positions have SL/TP set. An unprotected winner can become a loser in one candle. Flag to user immediately if any position lacks protection.
- Thesis check: if the reason you entered is gone, close
- Correlated positions: multiple bets in the same direction = one big bet. Size accordingly
- When in doubt, reduce size. You can always add back

## 3. Don't Make Impulsive Trades

If you didn't plan it before the session, you don't take it during the session.

- No entries within 5 minutes of a stop-out (cooldown)
- No entries based on a single candle or a single tick
- No "I'll just see what's happening" entries
- Every entry must pass: "Is this backed by something I validated, or am I guessing?"
- **Counter-trend entry filter:** Buying resistance after a profit-taking leg (fading into a fresh swing high/low) is a scalper's bet, not a structurally sound entry. Validated preference from user (Jun 20): this type of entry "not exactly how I want it." Default SKIP on counter-trend fade entries unless the preceding session trended $500+ with clear exhaustion signals (long wicks, volume drop, multiple failed breaks).

## 4. No Weekend Carries

Flat by Saturday 00:00 BKK (Friday 17:00 UTC). No exceptions.

Weekend BTC is thin books, no institutional flow, no real price discovery. Asymmetric gap risk on Sunday open (gaps always favour the trapped). A thesis valid for 6 consecutive sessions can still get liquidated by a single Sunday open gap against it — this exact scenario was the catalyst for this rule (Jun 20, 6-session short carry reviewed over weekend).

**Exempt:** 5m catchup executor auto-closes via SL/TP/max-hold. 
**Not exempt:** Killzone positions, manual carries, any position held past Friday 17:00 UTC.
**Override:** Only with explicit user direction — "I am aware of the weekend gap risk and choosing to hold."

## 5. Honest Ops and Thesis Reporting

### Unfilled setups are not trading wins

- Do not headline an unfilled setup as `read right`. Report `No trade / setup unfilled / realized P&L zero`, with forecast accuracy separately and only against a timestamped pre-move forecast, deadline, and invalidation.
- A target touched before entry is not a trade TP or evidence that the full conditional setup was correct. Direction can be right while the entry-path forecast fails.
- Distinguish an unfilled planned limit from an operational execution failure. Call a fumble only when a contemporaneously valid executable opportunity was missed; do not invent an alternative entry with hindsight.
- Repeated directionally correct but unfilled calls are an unresolved entry-design/monetization problem, not repeated successes. Evaluate the complete strategy on realized net results, missed opportunities, and risk—not directional praise. Do not force trades merely to avoid zero P&L.

### No post-hoc signal laundering

- A label such as **bear trap**, **bull trap**, **reversal**, or **exhaustion** only has trading value if it was identified before entry/management action, with a stated trigger or invalidation.
- If a carried position reaches its predefined SL, classify the original thesis as **wrong read / invalidated**. Do not use the subsequent price action to retroactively make the report sound perceptive.
- Separate chronology explicitly: **pre-trade call → execution result → post-stop observation**. A post-stop reclaim can inform the next session, but it does not redeem the stopped thesis.
- Example: `Short stopped at 78,700; bearish thesis invalidated by reclaim above 78,900. After the stop, price action formed what is now recognizable as a bear trap.` Never shorten that to `bear trap` as though it was called beforehand.

When a session analysis runs late, a cron misfires, or any operational failure causes a missed entry:

- **Own the failure.** The ops report must distinguish "structural skip" (conviction <70%, dead zone, catalyst block) from "missed because system was broken."
- **Do NOT retroactively rationalize** a timing failure as structural discipline. "Entry window closed" when the real reason is the analysis fired 1h into the session is a fabrication, not analysis.
- **Fix the root cause before delivering the verdict.** If a cron schedule is wrong, fix the schedule first. The final report then says "schedule fixed, won't happen again" — not "entry window closed."
- **Fundamental distinction:** a correct structural skip and a missed entry due to ops failure are different things. the operator tracks this difference. Mixing them erodes trust in the structural analysis.
