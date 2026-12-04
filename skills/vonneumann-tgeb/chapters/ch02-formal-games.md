# Ch.2 — General Formal Description of Games (pp. 46–84)

## The move-based ontology
A game = alternating **moves**; each move is either *chance* (probability distribution, nobody's will) or *personal* (a player chooses among alternatives). What makes a move strategic is the **information set**: which previous outcomes the choosing player knows. All of poker vs. chess reduces to this one distinction.

## The technical trinity (§6)
- **Preliminarity**: a move's alternatives are trimmed by prior outcomes (you can't raise what you can't see).
- **Transitivity / signaling**: knowledge travels forward; a signal is any perceptible act that narrows another player's information sets.
- **Strategy**: a complete *function* — one decided response for every information set the player could ever face. Fixing all strategies + chance converts the whole game into a single lottery over outcomes (§11): the "final simplification."

## The zero-sum restriction (§11.4)
Imposed **provisionally** as a scaffold: it makes total payoff constant, so the theory of two players reduces to one matrix. The authors flag it openly as a special case, generalized in Ch. XI (via the fictitious player, then coalitions).

## Set/partitions formalism (§8–10)
Information sets are **partitions** of the history tree; the axioms of games are literally axioms about which partitions are admissible. This is where "imperfect information" stops being a metaphor and becomes set algebra.

## Trading mapping
- Your signal stack is a **partition refinement** question: which past events may condition the current act? Backtest leakage = violating preliminarity (using information the move didn't have).
- A trading system *is* a strategy in the formal sense — a total function over information sets. Underspecified corners (unseen regimes) are information sets where your strategy function is undefined: those are exactly where live drift bites.
- Zero-sum scaffold: per-trade PnL is zero-sum against counterparties (fees aside) — the scaffold fits fills and microstructure, breaks for alpha that grows the pie; Ch.11's generalization is where investor surplus lives.
