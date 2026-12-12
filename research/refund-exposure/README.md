# Refund exposure at a fixed error rate

[Read the technical note](https://scorai.casano.in/field-notes/) · [Try the interactive figure](https://scorai.casano.in/field-notes/#experiment) · [View the results](refund_results.csv)

Ankush Singh · SCOR AI · 12 December 2026

## Question

How does the placement of 100 erroneous approvals across 10,000 refunds affect the amount that remains after review?

The fixture has 9,000 refunds of $20, 900 of $200 and 100 of $2,000. Every run uses the same list of values. No live orders or personal data are involved. This is a deterministic sensitivity analysis, with no sampled model predictions.

| Error placement | Wrong $20 / $200 / $2,000 | Gross | Left after review* |
| --- | --- | ---: | ---: |
| Small | 100 / 0 / 0 | $2,000 | $2,000 |
| Proportional | 90 / 9 / 1 | $5,600 | $3,800 |
| Large | 0 / 0 / 100 | $200,000 | $20,000 |

*Review amounts strictly above $250. Assume reviewers catch 90% of incorrect value sent for review.

## Reproduce

Run these commands from this folder with Python 3.9 or newer. No external packages are required.

```sh
python refund_exposure.py
python -m unittest -v
```

The script emits all 27 combinations of three placements, three thresholds and three review recall levels as CSV. Tests independently check every result against arithmetic on the three price tiers and compare the saved CSV with fresh output. The interactive figure also permits intermediate recall settings.

## What the experiment can establish

For this proportional mix, a $100 threshold leaves $2,180 of expected incorrect value. The extra 900 reviews prevent $1,620, a break-even value of $1.80 per additional review. This calculation excludes the cost of delays, reversals, partial refunds and customer impact. It cannot establish an optimal threshold for a live merchant.

The next study would compare cost and delay on independently labelled decisions, reporting uncertainty and error distribution by order value before making any claims about real agents.

## Background

- [Yao et al., τ-bench](https://arxiv.org/abs/2406.12045) explores reliability in tool-using service agents.
- [Instance-Dependent Cost-Sensitive Learning for Detecting Transfer Fraud](https://lirias.kuleuven.be/retrieve/a0422c2a-6a88-4a20-b2b2-68b4994885f6) provides context for measuring unequal error costs.

This is an AI-assisted technical demonstration, independently reproducible and not peer reviewed.
