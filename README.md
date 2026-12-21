# Clinical research in Africa
Damilare Keshinro | Python • SQL • JavaScript

Open index.html directly, or deploy only index.html to a static host such as GitHub Pages. No server code or keys are required. The first load includes all records. Select a country, status, sponsor or year for detail. The CSV includes all matching studies, one per row.

## How concentrated is registered research activity?

Of 616,910 ClinicalTrials.gov records, 27,878 (4.52%) listed a site in at least one of 54 African countries on 21 December 2026. The cohort covers all conditions, including 22,186 interventional trials, 5,679 observational studies and 13 expanded-access records. The latter two groups can be excluded using the interventional shortcut.

Egypt appeared in 18,202 records (65.3%), followed by South Africa (3,899) and Uganda (988). São Tomé and Príncipe had no matching listed sites. This is a finding about registry coverage only. Across the 21 African countries classified as low income in the World Bank snapshot, 2,870 distinct studies had a listed location (10.3% of the African cohort).

Recorded starts rose from 2,241 in 2021 to 2,772 in 2024, then fell to 2,697 in 2025. Planned dates and registration delays affect comparisons. Use completed calendar years and check local registries and site capacity before prioritising new research partnerships. A population or disease-burden benchmark and site-level recruitment figures would be needed to evaluate representation.

## Counting rules

1,140 studies spanned multiple African countries. Summing country counts gives 30,087 entries, overstating distinct records by 2,209. The country table uses distinct registry ID and country pairs. Study counts and enrollment medians use unique registry IDs. Enrollment covers all sites globally. Actual and estimated values are separate. Records without a reported count and basis are excluded from medians. Sponsor categories reflect the lead sponsor only.

Malaria and other text searches match substrings of reported condition labels. Synonyms are not automatically included. Charts show the most frequent labels among matching studies and can include co-occurring conditions. A study with sites in different income groups can enter both selections. Income categories use a single snapshot across years. Regional totals are independent registry searches using the lists in benchmarks.py, include overlapping studies and have different territorial coverage. Africa excludes dependent territories. Global totals include records without location information. This is a registry sample, not a worldwide census.

## Reproduce

Use Python 3.11+ in this directory. Run `python build.py` to recreate index.html and CSV tables offline from records.json and meta.json. SQL checks all 54 counts against registry field statistics. The records array follows the column order of the dashboard CSV. For a new snapshot run `python fetch.py`, then `python benchmarks.py`, then `python build.py` in a separate copy. Check country aliases and update this narrative for new snapshots. Registry updates between requests can cause validation failures.

Data processed from [ClinicalTrials.gov](https://clinicaltrials.gov/data-api/api) under its [terms](https://clinicaltrials.gov/about-site/terms-conditions) and [World Bank country data](https://api.worldbank.org/v2/country?format=json&per_page=400). Independent portfolio project. No employer data or endorsement.
Type in Condition or Lead sponsor for a partial match. Open the dropdown and choose a name for an exact match. Use All studies to reset.
