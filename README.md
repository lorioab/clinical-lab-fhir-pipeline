# Clinical Laboratory Data to FHIR Pipeline

## Overview

This project demonstrates an end-to-end data pipeline for processing synthetic clinical laboratory data and transforming it into interoperable HL7 FHIR resources.

The pipeline performs data profiling, cleaning, terminology auditing, unit standardization, FHIR transformation, and structural validation of laboratory observations.

## Objectives

- Profile and assess the quality of clinical laboratory data.
- Clean and prepare laboratory records for transformation.
- Audit laboratory codes against LOINC.
- Standardize laboratory units using UCUM candidate mappings.
- Transform laboratory records into FHIR Observation resources.
- Generate a FHIR Bundle for interoperability.
- Implement automated structural validation and reporting.

## Technologies and Standards

- Python
- Pandas
- JSON
- LOINC
- UCUM
- HL7 FHIR
- Git and GitHub

## Dataset

The project uses a synthetic healthcare dataset containing clinical observations.

| Dataset characteristic | Value |
|---|---:|
| Total source observations | 86,168 |
| Laboratory observations | 39,130 |
| Numeric laboratory results | 31,317 |
| Text laboratory results | 7,813 |
| Unique laboratory codes | 134 |
| Records with missing units | 95 |

The dataset was filtered to laboratory observations for the terminology mapping and FHIR transformation workflow.

## Pipeline Workflow

```text
Raw Clinical Data
       |
       v
Data Profiling
       |
       v
Data Cleaning
       |
       v
Laboratory Data Extraction
       |
       v
LOINC Terminology Audit
       |
       v
UCUM Unit Audit and Normalization
       |
       v
FHIR Observation Transformation
       |
       v
FHIR Bundle Generation
       |
       v
Structural Validation
       |
       v
Validation Report
```

## Project Structure

```text
clinical-lab-fhir-pipeline/
│
├── data/
│   ├── raw/
│   │   └── observations.csv
│   ├── processed/
│   │   ├── laboratory_observations.csv
