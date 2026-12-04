# Pars II: De Permutationibus & Combinationibus (Counting Machinery)

## Core Idea
Before you can assign a probability you must COUNT; Pars II builds the full counting toolkit — permutations, combinations, figurate numbers — and proves the aggregation rules that turn counts into dice-and-cards probabilities.

## Frameworks Introduced
- **Permutationes**: arrangements of n distinct things: n·(n−1)·…·1.
- **Combinationes (f.n.)**: selections without order; the combinational number `C(n,k)`, developed via the arithmetic triangle (figurate numbers), with the additive rule C(n,k)=C(n−1,k−1)+C(n−1,k) proved by pairing.
- **Connumeratio / aggregation**: number of ways to draw from mixed classes — product rule across classes, sum rule across disjoint cases (proved for the class-based drawing problems).
- **Figurate numbers**: triangular, pyramidal, triangular-pyramidal orders — the era's name for binomial-coefficient families, used exactly like modern C(n,k) tables.

## Key Concepts
- **Exercitationes**: the worked problem-sequence by which each rule is proven and drilled.
- **Class-based counting**: problems of drawing `m` objects from boxes holding several sorts — handled by expanding products and collecting coefficients (combinatorial generating logic, pre-generating-functions vocabulary).
- **Cyclic / mirror symmetries**: reductions by what's invariant (necklaces, arrangements of letters with repeats — e.g., arrangements of "EVRIVLLANOBBOC" class of problems).

## Mental Models
- "No countable cases → no probability." Counting is not a preliminary; it IS the model.
- The triangle as lookup table: build small, extend by addition, never re-derive by hand.

## Anti-patterns
- **Overcounting by ignoring identical elements** (permutations of multiset).
- **Mixing sum and product rules** across dependent vs independent selections.

## Worked Example
Grounded verbatim register: Pars II ends in the doctrine of combinations "quos foli charaCteres reliqui ne…" — the multiset-arrangement problems (words with repeated letters). Method: n! arrangements ÷ (product of repeat-factorials) — first stated here for words, now standard.

## Key Takeaways
1. Counts feed weights; weights feed expectatio. All of Part I rests on Part II.
2. Sum rule for disjoint cases, product rule for stages — get this wrong and every downstream number is wrong.
3. Multiset counting (÷ repeat-factorials) is the earliest systematic fix for overcounting.
4. Build coefficient tables once, extend additively.

## Connects To
- **Pars III**: applies this toolkit to 24 real games.
- **Pars IV**: gives probabilities a philosophical ground — the binomial(n,p) machinery used for the law-of-large-numbers argument is Pars II's triangle plus a p.
- **Modern**: risk-per-bin counting in backtests — n trades in a bin, k adverse: the same C(n,k) logic underlies tail estimates.
