# Kanban-Driven Parameter Sweep Workflow

A reusable pattern for running systematic experiments on signal engine patterns.

## When to use

- Testing a new pattern's viability
- Running a wide SL/TP grid sweep
- Re-validating all patterns after a data or logic change
- Any multi-pattern analysis where each pattern needs individual reporting

## Workflow

### Step 1: Create a board

```
hermes kanban boards create <short-name> --name "Name" \
  --description "Description of the sweep" --icon 📊 --switch
```

### Step 2: Create per-pattern tasks

```
hermes kanban create "SL/TP sweep: vwap_reclaim" \
  --body "Run CPVC with wide SL/TP grid (18 combos: SL 0.15-1.0%, TP ratios 1.0-3.0x). Report best Sharpe, WR, fold spread." \
  --assignee researcher --priority 3
```

### Step 3: Run each pattern

```
python3 backtest-patterns.py --patterns=vwap_reclaim
```

### Step 4: Complete task with results

```
hermes kanban complete t_abc123 --result "Best: SL=0.15% TP=0.22% Sharpe=61.4 WR=66.6% spread=56.2% ❌ 0/216 validated"
```

### Step 5: Comment key findings

```
hermes kanban comment t_abc123 "Key insight: All patterns converge on SL=0.15% as optimal. Tight scalping."
```

## Why this beats running manually

- Each pattern gets its own card with full results
- Historical record of every sweep (board persists)
- Can assign to different profiles for parallel work
- Results survive context compaction/parent interruptions
- Dashboard provides visual overview of all sweeps
