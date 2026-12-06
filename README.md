# Weekly Business Review Kit

Turns OKR numbers and an action list into a one-page weekly business review: status of every key result, what is off track, which actions are overdue and what falls due in the next 7 days. The kind of pack a Chief of Staff prepares before a leadership review.

All data is fictional (sample data).

## Run it

```
python wbr.py data/okrs.csv data/actions.csv 2026-03-13
```

Python 3 only, no packages. The sample output is in sample_output.md.

## Status rule

90% or more of target is Green, 70 to 89% is Amber, below 70% is Red. For measures where lower is better (like cost per order) the ratio is target divided by actual.

## Files

- data/okrs.csv: objectives, key results, owners, target and actual
- data/actions.csv: action tracker with owner, due date and status
- wbr.py: builds the review
