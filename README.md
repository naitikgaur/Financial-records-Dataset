# Market Research Repository

**Release:** v1.0 (prepared 31 October 2026)  
**Purpose:** Reproducible public-market, corporate-finance, valuation and transaction research  
**Coverage:** Selected historical snapshots plus acquisition pipelines for official public records

## What is included

This release is an analyst-ready research foundation, not a claimed archive of private investment-banking mandates. It contains:

- Selected historical regulatory, valuation and financing datasets already included in the package.
- A reproducible SEC XBRL acquisition and normalization pipeline for actual filed financial facts.
- A SEC filing-event pipeline for publicly disclosed merger, acquisition and business-combination filing records.
- A Companies House API pipeline for UK filing history and accounts-document metadata/downloads, using the user's own API credential.
- Original, formula-driven DCF, trading-comparables and LBO model templates created for this repository.
- Data dictionaries, validation checks, provenance controls and licensing guidance.

## Important data-status distinction

The checked-in historical extracts are the only populated datasets in this release. The SEC and Companies House pipelines are ready to acquire actual records, but **no fresh raw SEC or Companies House records were downloaded into this release** because the execution environment had no outbound network access and no Companies House API credential was supplied. No empty or fabricated records are represented as acquired data.

Public filings are public disclosure records. They are not confidential CIMs, private diligence files, internal investment committee packs, client correspondence or evidence of having advised on a deal.

## Existing populated research extracts

| Path | Coverage |
|---|---|
| `data/regulatory/us_hsr_thresholds_2020_2026.csv` | U.S. HSR thresholds, 2020–2026 |
| `data/regulatory/us_hsr_filings_aggregate.csv` | Aggregate HSR filing statistics, FY2023–FY2025 |
| `data/valuation/us_industry_cost_of_capital_selected_2026_01.csv` | Selected industry cost-of-capital data, 15 Jan 2026 snapshot |
| `data/macro/ma_financing_rates_snapshot_2026_08_26.csv` | Financing-rate snapshot, 26 Aug 2026 |
| `data/inventory/` | Source register and included-file manifest |

## Run the acquisition pipelines

Python 3.10+:

```bash
pip install -r requirements.txt
```

### SEC actual company financial facts

SEC's official XBRL APIs do not require an API key. Use a descriptive User-Agent with a monitored contact email and observe SEC fair-access rules.

```bash
export SEC_USER_AGENT="Market Research Repository contact you@example.com"
python scripts/fetch_sec_companyfacts.py --ciks 0000320193 0000789019 0001018724 0001652044
```

The output contains CIK identifiers, filing accession numbers, taxonomy tags, units, period dates and values. Issuer display names are intentionally omitted from normalized output. Raw source JSON is retained separately for audit. Use your own target CIK list and document your selection rationale.

### Public transaction-related filing events

```bash
export SEC_USER_AGENT="Market Research Repository contact you@example.com"
python scripts/fetch_sec_transaction_filings.py --ciks 0000320193 0000789019 --forms 8-K 425 DEFM14A S-4
```

This identifies public filing events for subsequent analyst review. A filing hit is not automatically a completed transaction. Analysts must inspect the filing, classify event status, capture announced/closed/terminated dates and retain the source accession URL.

### UK Companies House accounts

Register for an API key and set it as an environment variable. Do not commit credentials.

```bash
export COMPANIES_HOUSE_API_KEY="your_api_key"
python scripts/fetch_companies_house_accounts.py --company-numbers 00000006 00000010
```

The script captures filing history and downloads accounts document content where available. The Companies House API requires authentication. Availability and format of accounts vary; some filings are not machine-readable iXBRL.

## Original analytical models

`models/market_research_financial_models_v1.xlsx` contains original, editable DCF, trading-comparables and LBO templates. These are not third-party licensed banking models and do not purport to be used in any real mandate. They are internally authored analytical tools with visible assumptions and formula cells.

## Quality controls

- Never replace missing financial facts with zero.
- Preserve filing accession, source URL, form, taxonomy, unit, period and filing date.
- Distinguish fiscal periods from calendar periods.
- Preserve restatements as separate filing observations.
- Keep transaction announcement, signing, closing and termination states separate.
- Do not infer transaction consideration from an incomplete filing reference.
- Do not publish credentials, private correspondence or personal data.
- Review source-specific licence and terms before redistribution or commercial sublicensing.
- Maintain a retrieval log and rerun validation after each acquisition batch.

## Repository limitations

This is a v1.0 public-source research package. It is not a complete commercial investment-banking workflow corpus. Authentic private workflow artefacts require contribution by their rights holders, documented permissions, redaction protocols and chain-of-custody records. The repository cannot manufacture those artefacts.

## Disclaimer

For research and educational purposes only. Not investment, legal, tax, accounting, valuation or transaction advice. Verify every source record and model assumption before relying on it.
