# Pars IV: Ars Conjectandi Proper — Civil, Moral & Economic Uses of Probability

## Core Idea
Probability is a GRADE of certainty: full certainty is 1, and partial certainty is a fraction of it — grounded either a priori (count cases) or a posteriori (observe frequencies), the latter being the only path when nature withholds the case structure. This is where the law of large numbers is born.

## Frameworks Introduced
- **Certitudo = 1, probabilitas = fraction**: "certitudo integra & absoluta, quam littera ω vel unitate 1 designamus" — certainty marked 1; probability measured as parts of it.
  - When to use: every time a "how sure is that" question arises — quantified, never verbal.
- **A priori vs a posteriori**: "quod a priori quæri non datur, saltem a posteriori, hoc est, ex eventu in similibus exemplis multoties observato" — where the case-structure is hidden, take probabilities from long-run observed frequencies.
  - Worked example (grounded): the dying-language example — a word's age guessed from the rate at which surviving documents use it, as one reads a man's age from his skin; probabilities recovered from frequencies, no case structure needed.
- **Moral certainty (certitudo moralis)**: a probability so high that a prudent man does not distinguish it from certainty in civil life
- **The Theorem (law of large numbers, Bernoulli 1713)**: for any true ratio r:θ of cases, enough observations make it MORALLY CERTAIN that the observed frequency falls within ANY fixed band around r:θ. Quantified: fix the band and the moral-certainty level; the required n is COMPUTABLE (his worked Scholium tables give n ≈ 25,550 trials for his chosen tolerance, with n ≈ 31,660 in the adjacent bound).
  - Why it works: frequencies re-weight with observation while the true ratio stays fixed; deviations are self-diluting.
  - Failure mode (his own): you need the TRUE ratio to be fixed — regime change breaks the inference.
- **Probability of causes (the inverse problem)**: from observed event frequencies back toward the underlying case-ratio — posed but NOT solved here (Bayes 1763, Laplace 1774 supply the machinery).

## Key Concepts
- **Grades of certainty**: unbounded scale compressed into [0,1] by convention.
- **Universal axiom**: what is probable must be treated as certain in proportion to its grade — proportionality is the discipline.
- **Regulae for civil life**: weigh arguments pro/contra, purge non-necessary ones, count what remains — with the warning that most arguments are only probable, and their weights are composite.
- **Evidence/argument weighing**: strong-but-few vs weak-but-many arguments; compositio of independent probable arguments.

## Mental Models
- Think of probability as partial possession of certainty: hold 0.95, act as you would holding 0.95 of the stake.
- Long-run frequency as a microscope: individual trials are noisy, aggregates are lawful.
- The world gives frequencies; the model gives case-structures; Pars IV is the treaty between them.

## Anti-patterns
- **Treating "morally certain" as certain** in stakes that compound (the tail eats you — his own limit-cases show the fraction, never 1).
- **A-posteriori inference on shifting case-structures** (regime drift) — the one assumption the Theorem cannot buy back.
- **Weighing arguments without counting**: verbal certainty-stacking instead of graded weights.

## Worked Example
The binomial bounds: Bernoulli's Scholium tables — to pin observed frequency within a small band around the true ratio with moral certainty, n = 25,550 trials suffices for his chosen tolerances; doubling tightness roughly quadruples n. The shape (n ~ ε⁻² at fixed confidence) is his, 200 years before Chebyshev formalized it.

## Key Takeaways
1. Probability = graded certainty on a [0,1] scale; quantify or abstain.
2. No a-priori structure → frequencies are the only honest source — but ONLY under a stable generating process.
3. Moral certainty is a threshold you DECLARE before observing, not after.
4. The required sample size for a tolerance is computable — plan n before the experiment, not after.
5. The inverse problem (cause recovery) is open in 1713 — respect the gap; don't eyeball it.

## Connects To
- **Pars II/III**: supplies binomial counting and the games' a-priori cases.
- **Modern certified-edge gate (≥0.05R with CI excluding 0)**: identical skeleton — declared tolerance, declared confidence, computable n. A sign-held-but-underpowered verdict IS Bernoulli's n-too-small case.
- **Drift doctrine**: the Theorem's stability assumption is exactly what drift gates protect.
