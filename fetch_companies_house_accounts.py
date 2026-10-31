#!/usr/bin/env python3
"""Fetch Companies House filing history and accounts documents for supplied company numbers."""
import argparse, base64, csv, json, os, pathlib, re, time, urllib.request

API="https://api.company-information.service.gov.uk"
OUT=pathlib.Path("data/public_filings/uk_accounts")
FIELDS=["company_number","category","description","filing_date","transaction_id","document_metadata_url","source_url"]

def request(url,key):
    token=base64.b64encode((key+":").encode()).decode()
    req=urllib.request.Request(url,headers={"Authorization":"Basic "+token,"Accept":"application/json"})
    with urllib.request.urlopen(req,timeout=60) as r: return r.read(),r.headers.get("Content-Type","")

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--company-numbers",nargs="+",required=True)
    args=ap.parse_args()
    key=os.environ.get("COMPANIES_HOUSE_API_KEY")
    if not key: raise SystemExit("Set COMPANIES_HOUSE_API_KEY. Never commit this key.")
    OUT.mkdir(parents=True,exist_ok=True); rows=[]
    for number in args.company_numbers:
        url=f"{API}/company/{number}/filing-history?items_per_page=100"
        raw,_=request(url,key); payload=json.loads(raw.decode())
        (OUT/f"{number}_filing_history.json").write_text(json.dumps(payload,indent=2),encoding="utf-8")
        for item in payload.get("items",[]):
            if item.get("category")!="accounts": continue
            meta=item.get("links",{}).get("document_metadata")
            rows.append({"company_number":number,"category":item.get("category"),
                "description":item.get("description"),"filing_date":item.get("date"),
                "transaction_id":item.get("transaction_id"),"document_metadata_url":meta,
                "source_url":f"https://find-and-update.company-information.service.gov.uk/company/{number}/filing-history"})
            if meta:
                doc_url=meta if meta.startswith("http") else "https://document-api.company-information.service.gov.uk"+meta
                try:
                    body,_=request(doc_url,key)
                    meta_obj=json.loads(body.decode())
                    content=meta_obj.get("links",{}).get("document")
                    if content:
                        content_url=content if content.startswith("http") else "https://document-api.company-information.service.gov.uk"+content
                        doc,ctype=request(content_url,key)
                        ext=".html" if "html" in ctype else ".pdf" if "pdf" in ctype else ".bin"
                        safe=re.sub(r"[^A-Za-z0-9_-]","_",str(item.get("transaction_id") or item.get("date") or "filing"))
                        (OUT/f"{number}_{safe}{ext}").write_bytes(doc)
                except Exception as exc:
                    print(f"Document unavailable for {number}: {exc}")
            time.sleep(.15)
    with (OUT/"filing_history.csv").open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=FIELDS);w.writeheader();w.writerows(rows)
    print(f"Wrote {len(rows)} accounts filing records to {OUT}. Check each document's format and rights.")

if __name__=="__main__": main()
