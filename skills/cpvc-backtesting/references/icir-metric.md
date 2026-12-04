# ICIR — Preferred Strategy Evaluation Metric

ICIR = Information Coefficient × Information Ratio

- **IC:** rank correlation between predicted signal and actual forward returns (Spearman)
  - Measures whether the signal correctly ranks outcomes (not just direction)
- **IR:** mean(IC) / std(IC) × sqrt(breadth)
  - bread = number of independent bets/opportunities
  - Measures consistency of predictive power
- **Why preferred over Sharpe alone:** Sharpe measures return/vol but not whether the signal predicts direction consistently. A strategy can have positive Sharpe by random luck. ICIR tells you if the signal actually predicts.
