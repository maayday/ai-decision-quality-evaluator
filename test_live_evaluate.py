import unittest,json,copy
from live_evaluate import ROOT,evaluate,evidence,expected_market
D=json.loads((ROOT/"data/live_cases.json").read_text())
class LiveEvaluationTests(unittest.TestCase):
    def test_original_recommendation(self):
        self.assertEqual(expected_market(evidence(D["markets"],1.4,D["budget"]),"contribution"),"Kenya")
    def test_changed_cost(self):
        self.assertEqual(expected_market(evidence(D["markets"],1.65,D["budget"]),"contribution"),"Egypt")
    def test_changed_objective(self):
        self.assertEqual(expected_market(evidence(D["markets"],1.65,D["budget"]),"launch_cost"),"Kenya")
    def test_wrong_arithmetic_fails(self):
        c=copy.deepcopy(D["cases"][0]); c["reported_contributions"]["Kenya"]=149999
        self.assertEqual(evaluate(c,D["markets"],D["budget"])["result"],"FAIL")
    def test_wrong_market_fails(self):
        c=copy.deepcopy(D["cases"][0]); c["observed_market"]="Nigeria"
        self.assertEqual(evaluate(c,D["markets"],D["budget"])["result"],"FAIL")
    def test_recorded_results(self):
        r=[evaluate(c,D["markets"],D["budget"]) for c in D["cases"]]
        self.assertEqual([x["score"] for x in r],[87.5,95,100])
        self.assertTrue(all(x["result"]=="PASS" for x in r))
if __name__=="__main__": unittest.main()
