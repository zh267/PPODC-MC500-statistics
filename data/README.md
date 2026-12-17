# Table 6 data and verification

This directory contains the outcomes of 1,500 Monte Carlo trials, with 500 paired trial identifiers per method. Use the combination of `method` and `seed` to identify a row. All trials are included, including trials that did not meet one or both criteria.

| File | Contents |
| --- | --- |
| [trials.csv](trials.csv) | Nine outcome and identifier fields from the trial log, without the six fixed configuration fields |
| [summary_original.csv](summary_original.csv) | Original aggregate statistics at full recorded precision |
| [table6.csv](table6.csv) | Recalculated statistics rounded to the precision in Table 6 |
| [cross_table.csv](cross_table.csv) | Joint counts of mission completion and envelope satisfaction |

## Reading the counts

Envelope satisfaction requires the maximum normalized error in the evaluated samples to be strictly below 1. Completion is recorded separately. Both rates use all 500 trials per method as the denominator.

| Method | Both criteria | Completion only | Envelope only | Neither |
| --- | ---: | ---: | ---: | ---: |
| PN-align | 0 | 498 | 0 | 2 |
| PPC-inversion | 401 | 82 | 0 | 17 |
| Proposed | 484 | 14 | 0 | 2 |

## Verification

From the repository root, run `python3 verify.py` with Python 3.9 or later. The script uses the standard library and checks the original summary, the 95% Wilson intervals for completion, the sample standard deviations, the quartiles, and the two derived tables. It requires no network connection. Pass `--write` to regenerate the two derived tables.

This release supports statistical checks of Table 6 only. It contains no time-series trajectories or simulation engine. Method names follow the 500-trial records and should not be used to infer that identically named methods in other experiments share an implementation.
