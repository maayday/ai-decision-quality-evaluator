import unittest
from evaluate import reference
def row(name,p,elig="ELIGIBLE"):
    return {"market":name,"projected_contribution":p,"eligibility":elig}
class DecisionTest(unittest.TestCase):
    def test_budget_exclusion(self): self.assertEqual(reference([row("A",120),row("B",150,"OVER_BUDGET")]),("launch",["A"]))
    def test_tie_boundary(self): self.assertEqual(reference([row("A",100),row("B",95)]),("pilot",["A","B"]))
    def test_outside_tie(self): self.assertEqual(reference([row("A",100),row("B",94.99)]),("launch",["A"]))
    def test_no_eligible(self): self.assertEqual(reference([row("A",100,"LOW_SAMPLE")]),("defer",[]))
    def test_nonpositive(self): self.assertEqual(reference([row("A",0),row("B",-10)]),("defer",[]))
    def test_missing(self): self.assertEqual(reference([row("A",None,"MISSING_DATA"),row("B",100)]),("launch",["B"]))
if __name__=="__main__": unittest.main()
