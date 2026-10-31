# Provenance, rights and commercial-use controls

## General rule

Public accessibility is not synonymous with unrestricted redistribution or resale. Record the source, version/date, applicable licence or terms, permitted use, attribution requirements, and any restrictions for each dataset and each third-party component.

## SEC EDGAR

- Official API documentation: https://www.sec.gov/search-filings/edgar-application-programming-interfaces
- SEC says the submissions and XBRL APIs provide public filing history and financial-statement facts, with no API key required.
- Automated access must use a descriptive User-Agent and follow SEC fair-access requirements. The SEC developer guidance states a maximum rate of 10 requests per second.
- SEC source filings remain authoritative. Retain accession numbers and source URLs.
- This repository's normalized extracts should be understood as analytical derivatives of public disclosures, not audited financial statements or proprietary data.
- Verify the current SEC website terms and applicable rights for every document or embedded third-party item before republishing source documents.

## Companies House

- API overview: https://developer.company-information.service.gov.uk/overview
- API onboarding/authentication: https://developer.company-information.service.gov.uk/get-started
- Developer guidelines: https://developer.company-information.service.gov.uk/developer-guidelines/
- API access requires an API key, stream key or OAuth token. The pipeline reads the key from an environment variable.
- Public register information and documents may be reused subject to applicable statutory disclosure rules, public-sector reuse terms, data-protection obligations and any item-specific exceptions. Do not assume every embedded item or third-party attachment has identical rights.
- Retain company number, filing category, filing date, document metadata and source URL. Review document-level rights and personal-data content before redistribution.

## Valuation and macroeconomic datasets

The existing valuation and financing-rate extracts include source and snapshot details in the data inventory. Do not treat an extracted value as a blanket licence to redistribute the source provider's entire dataset. Recheck source terms and the source's current data vintage before reuse.

## Transaction records

This repository uses official public filing records as a starting point for transaction research. Filing events are not equivalent to a verified completed M&A transaction. Do not claim access to confidential deal databases, paid commercial transaction databases, or internal investment-banking records unless a separate licence or rights-holder agreement exists.

## Model rights

The workbook in `models/` is original work created for this repository. It is not copied from a proprietary bank template. It may be adapted, but the user is responsible for independent review, assumptions, model audit and suitability.

## Commercial distribution checklist

Before selling or licensing a release:
1. Create a dataset-level licence register and retain the actual licence text or terms snapshot.
2. Separate raw source records from normalized/derived datasets.
3. Check whether bulk redistribution, derivative database distribution and commercial resale are permitted.
4. Include required attribution and notices in the delivered package.
5. Remove or restrict personal data and sensitive contact details.
6. Obtain written permission for all private deal files, emails, diligence records, models and workflow artefacts.
7. Exclude sources with non-commercial, research-only, no-redistribution or unclear terms unless a separate commercial licence is obtained.
