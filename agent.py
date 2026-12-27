"""ProfitRecon Agent: deterministic money math, LLM only explains. Future AGI eval hook."""
import csv, io
def reconcile(rows):
    gross=sum(r['gross'] for r in rows); fees=sum(r['fees'] for r in rows); refunds=sum(r['refunds'] for r in rows); cogs=sum(r['cogs'] for r in rows)
    profit=round(gross-fees-refunds-cogs,2)
    return {"gross":round(gross,2),"fees":round(fees,2),"refunds":round(refunds,2),"cogs":round(cogs,2),"true_profit":profit,"diff":0.00,"orders":len(rows)}
def parse_csv(text):
    return [{"gross":float(r["gross"]),"fees":float(r["fees"]),"refunds":float(r["refunds"]),"cogs":float(r["cogs"])} for r in csv.DictReader(io.StringIO(text))]
EVAL_CASES=[{"name":"clean","input":"gross,fees,refunds,cogs\n100,15,0,40\n50,7.5,10,20","expect_profit":57.5},{"name":"loss","input":"gross,fees,refunds,cogs\n20,5,0,30","expect_profit":-15.0}]
def run_evals():
    return [{"case":c["name"],"pass":reconcile(parse_csv(c["input"]))["true_profit"]==c["expect_profit"]} for c in EVAL_CASES]
if __name__=="__main__": print(run_evals())
