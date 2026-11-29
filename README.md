# Clinical Laboratory Data to FHIR Pipeline

A Python pipeline for transforming synthetic clinical laboratory data into standardized HL7 FHIR resources.

## Overview

This project explores the transformation of clinical laboratory data into standardized HL7 FHIR resources using Python.

The pipeline uses synthetic healthcare data from Synthea to demonstrate data processing, validation, terminology standardization, and interoperability.

## Objectives

- Explore and process clinical laboratory data using Python
- Perform data quality checks and validation
- Identify and map laboratory tests to standardized terminology
- Transform laboratory records into FHIR Observation resources
- Export structured data in JSON format

## Technologies

- Python
- pandas
- CSV
- JSON
- HL7 FHIR
- LOINC

## Workflow

```text
Synthetic laboratory data
        ↓
Data extraction
        ↓
Data cleaning and validation
        ↓
Terminology mapping
        ↓
FHIR Observation transformation
        ↓
JSON export

**## Terminology Audit and LOINC Validation**

### Objective
To assess the consistency of laboratory terminology codes and descriptions in the synthetic dataset against an official LOINC reference table.

### Methodology
1. Extracted unique laboratory codes and standardized descriptions from the cleaned laboratory dataset.
2. Generated a terminology audit table containing code frequencies.
3. Loaded the official LOINC reference table.
4. Matched dataset codes against official LOINC codes using a left join.
5. Compared standardized dataset descriptions against official LOINC long common names using exact string comparison.
6. Classified description discrepancies for further review.
7. Recorded validation source and date.

### Results
- Unique laboratory codes assessed: **134**
- Codes matched in LOINC reference: **134 (100%)**
- Unmatched codes: **0**
- Exact description matches: **128**
- Description discrepancies: **6**

### Discrepancy Classification
| Type | Count |
|---|---:|
| Punctuation | 3 |
| Capitalization | 2 |
| Word order / wording | 1 |
| **Total** | **6** |

### Data Quality Decisions
- Original descriptions were preserved.
- Standardized descriptions were maintained in a separate column.
- Description discrepancies were documented rather than silently corrected.
- All 134 codes were successfully matched against the downloaded LOINC reference table.

### Limitations
Code matching confirms that the codes exist in the downloaded reference table. Exact description comparison identifies textual differences but does not independently establish semantic equivalence.

Further validation of specimen, units, result scale, and clinical context may be required.

### Output
`data/processed/terminology_audit.csv`
