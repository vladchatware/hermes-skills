# Cheatsheet — Bernoulli's Decision Rules

| Situation | Bernoulli's rule | Modern echo |
|---|---|---|
| Pricing an uncertain payoff | Weighted mean over EQUAL cases only | EV per trade in R |
| Long multi-round game | Recurse at next resolution point; never self-reference | Path-dependent position value |
| Complex game tree | Collapse symmetric cases, then count | Regime/outcome classes before statistics |
| Unknown probability, outcomes visible | Observe LONG, estimate p̂, price with it | Certified-edge from realized trade stats |
| "How sure is sure enough?" | Declare the moral-certainty threshold BEFORE observing | Pre-registered gate (≥0.05R, CI excl. 0) |
| Sample size question | n is computable from band + confidence | Underpowered = reclassified WAIT, not "failed" |
| Inference from frequencies | Valid only while the generating ratio is FIXED | Drift gates at every refit |
| Verbal arguments pro/contra | Grade them, weigh, sum — never stack adjectives | Numeric conviction, not conviction-narrative |

**Tells & smells (from the book's own anti-patterns)**
- "Equally likely" asserted without a count → probable overcount.
- Answer that references the quantity being priced → circular; redo recursively.
- Frequency inference on a period you suspect changed → the Theorem's one broken assumption.
- Moral certainty treated as absolute in compounding stakes → tail eats the book.
- Small observed sample driving skill estimates → Part IV's own n = 25,550 says look again.

**The one-sentence core**: probability is fractional certainty; count when you know the structure, observe long when you don't, declare thresholds first, and compute the n you need before you trust the frequency.
