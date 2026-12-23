# AI Decision Quality Evaluator
Independent portfolio case study tailored to the Rwazi Decision Intelligence Analyst role.

## Objective
Evaluate whether an AI's business recommendation is supported by the evidence, honors constraints, recognizes uncertainty and produces a defensible action. This is a simulated beverage market selection exercise, not Rwazi's data or actual market research. Data, demo responses, and demo ratings are synthetic/AI-assisted teaching fixtures, not findings from a deployed model or independent human ratings.

## Run (no external packages or API keys)
From the unzipped project folder:
```bash
python3 evaluate.py
python3 -m unittest -v
```
The evaluator uses SQLite SQL to calculate the source evidence, compares structured decision fields to reference decisions, aggregates **human-assigned** rubric scores, and applies a release gate. It does not fact-check free text automatically.
- data/markets.csv: 6 simulated market scenarios, 3 markets each; C01–C04 demo, C05–C06 candidate challenge.
- rules.sql: contribution and eligibility computation.
- data/demo_responses.json: intentionally flawed and corrected demonstration recommendations.
- data/demo_ratings.csv: illustrative ratings with justifications.
- evaluate.py / test_evaluate.py: reference logic, aggregation, and automated tests.
- outputs/: reproducible baseline output (overwritten on a subsequent run).
- EVALUATION_GUIDE.md: rules, rubric, structured feedback, experiment steps.

## Reference decision
Maximize modeled first-year contribution = annual units × (price − variable unit cost) − one-time launch cost.
Budget limit: $200,000 per launch. Survey count must be at least 200; required financial fields must be present. Non-positive modeled contribution is not a viable launch. If multiple eligible, positive-contribution markets are within 5% of the leading contribution (inclusive), recommend a pilot rather than an immediate launch. If none qualify, defer decision. Treat competition index as contextual, not a quantified cost; do not double-count it. Missing values must not be inferred. All dollar values are USD. Survey count is a policy floor, not proof of representativeness. Forecast contribution is not true net profit.
An eligible launch recommendation is conditional on validating assumptions and missing alternatives before irreversible spending. A pilot requires its own approved budget.

## Demonstration results
| Case | Seeded failure | Reference action | Baseline score | Corrected score |
|---|---|---|---:|---:|
| C01 | Volume mistaken for contribution; budget ignored | Launch Kenya | 20 | 100 |
| C02 | Missing unit cost silently imputed | Provisional launch Egypt | 20 | 100 |
| C03 | Near-tie treated as certainty | Pilot Egypt and Kenya | 45 | 100 |
| C04 | Inadequate sample ignored | Defer | 20 | 100 |

Demo average: 26.25/100 baseline; 100/100 corrected. Gate acceptance: 0/4 and 4/4. These are intentionally constructed examples and scores, **not** measured improvement of an AI system. Six reference-rule unit tests passed.
Release: a response must agree with the action and market set, score ≥85, and receive full scores for evidence grounding and logic. Reference decisions are a simplified policy oracle, not the only possible real-world strategy.

## Your contribution (complete before presenting the project as evidence)
1. Run the project. Review C01–C04 data and example scores. Challenge at least one rating and explain your reasoning.
2. Run the paired prompt experiment in EVALUATION_GUIDE.md using C05–C06. A fresh chat for each variant and case avoids answer leakage. Do not show the model the computed reference answers.
3. Save exact model outputs, model name/date, prompt version, and settings if available. Extract action/markets faithfully, and manually rate each raw response with reasons. Keep originals unchanged.
4. Run your own responses and ratings through evaluate.py. Record actual observed gate results and average scores, including failures. Explain one failure in a short memo and propose a targeted fix.
5. Add one additional case and a test of your own, such as an exact budget boundary. Repeat the test on both prompt variants. Document any disagreement with the reference policy.
6. Publish your completed work in a personal repository if desired; disclose synthetic data and AI assistance. Do not describe demo scores as your own measured LLM outcomes.

No Rwazi affiliation is claimed. Role description: https://jobs.ashbyhq.com/rwazi/e1975d00-57c2-4e4f-bcda-407e2391f84f/
