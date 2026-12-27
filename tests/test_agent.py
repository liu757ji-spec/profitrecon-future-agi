import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(__file__),'..'))
from agent import reconcile,parse_csv,run_evals
import unittest
class T(unittest.TestCase):
 def test_profit(self): self.assertEqual(reconcile(parse_csv("gross,fees,refunds,cogs\n100,15,0,40"))["true_profit"],45.0)
 def test_evals(self): self.assertTrue(all(r["pass"] for r in run_evals()))
 def test_diff(self): self.assertEqual(reconcile([])["diff"],0.00)
if __name__=="__main__": unittest.main()
