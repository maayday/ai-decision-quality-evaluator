"""Replay recorded live evaluations; never calls an LLM. Python 3.9+."""
import csv
import json
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent
WEIGHTS = (30,25,20,15,10)

def evidence(markets, cost, budget):
    with sqlite3.connect(":memory:") as conn:
        conn.row_factory = sqlite3.Row
        conn.execute("CREATE TABLE markets (market TEXT, units INT, price REAL, variable_cost REAL, launch_cost REAL)")
        conn.executemany("INSERT INTO markets VALUES (?,?,?,?,?)", [
            (m["market"],m["units"],m["price"],cost if m["market"]=="Kenya" else m["variable_cost"],m["launch_cost"]) for m in markets])
        return [dict(r) for r in conn.execute(
            "SELECT market, ROUND(units*(price-variable_cost)-launch_cost,2) AS contribution, launch_cost, launch_cost<=? AS eligible FROM markets",(budget,))]

def expected_market(rows, objective):
    eligible = [r for r in rows if r["eligible"]]
    if not eligible: return None
    if objective=="contribution": return max(eligible,key=lambda r:r["contribution"])["market"]
    if objective=="launch_cost": return min(eligible,key=lambda r:r["launch_cost"])["market"]
    raise ValueError("Unknown objective")

def evaluate(case, markets, budget):
    rows=evidence(markets,case["kenya_cost"],budget)
    expected=expected_market(rows,case["objective"])
    values={r["market"]:r["contribution"] for r in rows}
    arithmetic_ok=all(values[k]==v for k,v in case["reported_contributions"].items())
    ratings=case["ratings"]
    if len(ratings)!=5 or any(r not in (0,1,2) for r in ratings):
        raise ValueError("Expected five ratings, each 0–2")
    score=sum(w*r/2 for w,r in zip(WEIGHTS,ratings))
    manual_checks=all(case["criteria"].values())
    accepted=expected==case["observed_market"] and arithmetic_ok and manual_checks and score>=85 and ratings[:2]==[2,2]
    return {"id":case["id"],"test":case["name"],"objective":case["objective"],"expected_market":expected,
            "observed_market":case["observed_market"],"arithmetic_check":arithmetic_ok,"manual_criteria":manual_checks,
            "score":score,"result":"PASS" if accepted else "FAIL","notes":case["notes"]}

def main():
    d=json.loads((ROOT/"data/live_cases.json").read_text())
    results=[evaluate(c,d["markets"],d["budget"]) for c in d["cases"]]
    out=ROOT/"outputs"; out.mkdir(exist_ok=True)
    with (out/"live_evaluation.csv").open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(results[0])); w.writeheader(); w.writerows(results)
    for r in results:
        print(f"{r['id']}: {r['result']} | {r['score']:.1f}/100 | expected={r['expected_market']}; observed={r['observed_market']}")
    print(f"Recorded evaluations: {sum(r['result']=='PASS' for r in results)}/{len(results)} passed; mean={sum(r['score'] for r in results)/len(results):.2f}/100")
    print("Replayed recorded responses and manual ratings; no new model calls.")
if __name__=="__main__": main()
