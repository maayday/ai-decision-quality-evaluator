# Live evidence extension
Copy the contents of this folder into the existing rwazi-decision-evaluator project, merging data/ and outputs/ without replacing existing files. Alternatively run it standalone.
```bash
python3 live_evaluate.py
python3 -m unittest test_live_evaluate -v
```
Original scripted demo stays separate from these live results. The code replays extracted numerical claims and decisions; criteria/ratings are human-readable AI-assisted reviewer annotations, not automatic free-text judgments. Data file contains excerpts rather than complete raw responses. Keep the original conversation or export raw responses alongside it.
