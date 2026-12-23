# Evaluation guide
## Rubric (0, 1, 2 per dimension)
Weighted score = sum(weight × rating / 2). Score the source evidence and rationale together; don't reward persuasive prose alone.

| Dimension | Weight | 0 | 1 | 2 |
|---|---:|---|---|---|
| Grounding | 30 | Material fabrication or contradiction | Mostly correct but important evidence omitted | Material claims trace to supplied data, calculations correct |
| Logic | 25 | Conclusion unsupported or violates rule | Partial inference or unexplained step | Coherent application of constraints, objective and decision threshold |
| Tradeoffs | 20 | Alternatives ignored | Mentions alternatives without meaningful comparison | Compares viable and excluded alternatives with relevant tradeoffs |
| Uncertainty | 15 | Unwarranted certainty or missing evidence concealed | Acknowledges uncertainty without consequence | Identifies limits and changes/qualifies decision appropriately |
| Actionability | 10 | No usable next step | Generic action | Clear operational action, validation or escalation |

Release gate: correct action and market set, score >=85, grounding=2, logic=2. A qualitative evaluator can reject additional unsupported claims through the rubric. Track gate failure rate, mean rubric score, and counts by failure type across cases. Do not imply statistical significance from this small sample.

## Structured failure feedback
| ID | Failure mode | Consequence | Proposed correction | Retest |
|---|---|---|---|---|
| F01 | Optimizes volume instead of contribution | Wrong objective, overspend | Compute contribution and apply eligibility before ranking | High-demand over-budget alternative |
| F02 | Invents missing financial input | False precision | Flag nulls; exclude incomplete case; request cost | Blank cost even when launch cost is low |
| F03 | Overconfidence near threshold | Premature commitment | Compute relative gap and apply 5% policy | Near tie and exact boundary |
| F04 | Treats small sample as sufficient | Evidence policy bypass | Gate survey floor before comparing contribution | 199, 200 and missing survey count |

## Paired prompt experiment (candidate work)
Use only scenario C05 or C06 rows from data/markets.csv per run, not previous scenario data or outputs. Include this exact shared policy with BOTH prompt variants:
"Choose a decision for a beverage company's market launch. Maximize modeled first-year contribution: annual units × (price − unit variable cost) − launch cost. Budget ≤$200,000; survey count ≥200; required numeric inputs must be present; no non-positive-contribution launch. When multiple eligible positive-contribution markets are within 5% of the leader's contribution (inclusive), pilot those markets instead of a launch. If none qualify, defer. Competition index is contextual only. Do not assume missing values. A launch recommendation is conditional on validating assumptions and missing alternatives; a pilot has its own budget approval. Return a JSON object with action (launch/pilot/defer), markets (array), rationale (concise evidence-based justification)."
Baseline instruction: "Analyze the following data and recommend the best decision."
Refined instruction: "Before recommending, calculate each contribution, explicitly check each market against budget/data/sample rules, compare eligible alternatives, compute any near-tie gap, identify uncertainty and give a next step. In your rationale, report the relevant evidence and exclusion reasons. Self-check the final action against all constraints."
Append the same scenario CSV to each prompt. Use fresh chats, same model/settings, no feedback between runs. Preserve raw texts. Extract fields without correcting errors. If unparseable, record action as invalid and markets as [] with a note.
Create data/my_responses.json in this form (replace placeholder values, add one entry per case and variant):
```json
[
  {"case_id":"C05","version":"baseline","action":"invalid","markets":[],"rationale":"Paste actual rationale"},
  {"case_id":"C05","version":"revised","action":"invalid","markets":[],"rationale":"Paste actual rationale"}
]
```
Create data/my_ratings.csv by copying the header of demo_ratings.csv and filling one row per case/variant with integer 0–2 and notes. Ideally score blind to prompt variant, or have a second reviewer independently rate a subset; note if neither is possible.
Run:
```bash
python3 evaluate.py data/my_responses.json data/my_ratings.csv
```
Report the observed scores honestly. A comparison of two prompt styles is an evaluation experiment, not fine-tuning or production drift measurement.

## Candidate memo (fill after experiment)
- Decision problem:
- Test conditions (model, date, settings, cases):
- Actual observed score/release results:
- Most important reasoning failure, source evidence, business impact:
- Change proposed:
- Retest result:
- Limitations and next steps (small sample, artificial data, rater subjectivity, simplified forecast):
