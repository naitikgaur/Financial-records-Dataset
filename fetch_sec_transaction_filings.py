#!/usr/bin/env python3
"""Extract public SEC filing events that may relate to mergers/business combinations."""
import argparse, csv, json, os, pathlib, time, urllib.request

BASE = "https://data.sec.gov/submissions/CIK{}.json"
OUT = pathlib.Path("data/transactions/sec_transaction_filing_events.csv")
FIELDS = ["cik","form","filing_date","report_date","accession","primary_document","source_url","review_status"]

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--ciks", nargs="+", required=True)
    ap.add_argument("--forms", nargs="+", default=["8-K","425","DEFM14A","S-4","S-4/A","SC 14D9"])
    args=ap.parse_args()
    ua=os.environ.get("SEC_USER_AGENT")
    if not ua or "@" not in ua: raise SystemExit("Set SEC_USER_AGENT with a monitored contact email.")
    wanted=set(args.forms); rows=[]
    for raw in args.ciks:
        cik=str(raw).zfill(10); url=BASE.format(cik)
        req=urllib.request.Request(url,headers={"User-Agent":ua})
        with urllib.request.urlopen(req,timeout=60) as resp: data=json.loads(resp.read().decode())
        recent=data.get("filings",{}).get("recent",{})
        n=len(recent.get("form",[]))
        for i in range(n):
            form=recent["form"][i]
            if form not in wanted: continue
            acc=recent["accessionNumber"][i]; doc=recent["primaryDocument"][i]
            rows.append({"cik":cik,"form":form,"filing_date":recent["filingDate"][i],
                "report_date":(recent.get("reportDate") or [""]*n)[i],
                "accession":acc,"primary_document":doc,
                "source_url":f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{acc.replace('-','')}/{doc}",
                "review_status":"UNREVIEWED_PUBLIC_FILING"})
        time.sleep(.15)
    OUT.parent.mkdir(parents=True,exist_ok=True)
    with OUT.open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=FIELDS);w.writeheader();w.writerows(rows)
    print(f"Wrote {len(rows)} public filing events to {OUT}. These are not verified closed transactions.")

if __name__=="__main__": main()
