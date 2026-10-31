#!/usr/bin/env python3
"""Download SEC companyfacts JSON and create a normalized, issuer-name-free CSV."""
import argparse, csv, json, os, pathlib, time, urllib.request

BASE = "https://data.sec.gov/api/xbrl/companyfacts/CIK{}.json"
OUT = pathlib.Path("data/public_filings/sec_companyfacts")
FIELDS = ["cik","taxonomy","tag","label","unit","value","start","end","filed","form","accession","frame","source_url"]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ciks", nargs="+", required=True, help="10-digit SEC CIK identifiers")
    ap.add_argument("--sleep", type=float, default=0.15)
    args = ap.parse_args()
    ua = os.environ.get("SEC_USER_AGENT")
    if not ua or "@" not in ua:
        raise SystemExit("Set SEC_USER_AGENT to a descriptive name plus monitored contact email.")
    OUT.mkdir(parents=True, exist_ok=True)
    rows = []
    for raw in args.ciks:
        cik = str(raw).zfill(10)
        url = BASE.format(cik)
        req = urllib.request.Request(url, headers={"User-Agent": ua, "Accept-Encoding":"gzip, deflate"})
        with urllib.request.urlopen(req, timeout=60) as resp:
            payload = json.loads(resp.read().decode("utf-8"))
        raw_path = OUT / f"CIK{cik}.json"
        raw_path.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")
        facts = payload.get("facts", {})
        for taxonomy, concepts in facts.items():
            for tag, concept in concepts.items():
                for unit, observations in concept.get("units", {}).items():
                    for obs in observations:
                        rows.append({
                            "cik":cik, "taxonomy":taxonomy, "tag":tag,
                            "label":concept.get("label",""), "unit":unit,
                            "value":obs.get("val"), "start":obs.get("start",""),
                            "end":obs.get("end",""), "filed":obs.get("filed",""),
                            "form":obs.get("form",""), "accession":obs.get("accn",""),
                            "frame":obs.get("frame",""), "source_url":url
                        })
        time.sleep(max(args.sleep, 0.12))
    target = OUT / "normalized_companyfacts.csv"
    with target.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS); w.writeheader(); w.writerows(rows)
    print(f"Wrote {len(rows):,} fact observations to {target}")

if __name__ == "__main__":
    main()
