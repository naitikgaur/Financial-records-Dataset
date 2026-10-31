# Data dictionary and acquisition schemas

## SEC company facts normalized output

`data/public_filings/sec_companyfacts/normalized_companyfacts.csv`

| Field | Meaning |
|---|---|
| cik | SEC Central Index Key, zero-padded |
| taxonomy | XBRL taxonomy, e.g. us-gaap |
| tag | XBRL concept |
| label | Source concept label |
| unit | Reported unit |
| value | Reported numeric value |
| start | Duration start date; blank for instant facts |
| end | Period end / instant date |
| filed | Filing date |
| form | Filing form |
| accession | Filing accession number |
| frame | SEC frame, when supplied |
| source_url | SEC companyfacts JSON URL |

The pipeline intentionally omits issuer names. It preserves separate filing observations and does not silently collapse restatements.

## SEC transaction filing event output

`data/transactions/sec_transaction_filing_events.csv`

Includes CIK, form, filing date, accession, primary document and source URL. The pipeline does not infer deal status or consideration; those require analyst review.

## Companies House filing output

`data/public_filings/uk_accounts/filing_history.csv`

Includes company number, category, description, filing date, transaction ID, document metadata link, and source URL. Accounts document downloads are stored separately with original document IDs and file extensions where available.

## Model workbook

The workbook contains:
- DCF: revenue build, EBITDA, unlevered free cash flow, discounting, terminal value and enterprise/equity value bridge.
- Trading comparables: user-entered peer metrics, EV/Revenue and EV/EBITDA, median multiples and implied valuation.
- LBO: sources/uses, entry/exit valuation, debt paydown, sponsor equity and IRR/MOIC.

All example assumptions are clearly identified as editable illustrative inputs, not market observations.
