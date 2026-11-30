import pandas as pd
from pathlib import Path

# Locate the project folder
project_root = Path(__file__).resolve().parents[1]

# Locate the original dataset
data_path = project_root / "data" / "raw" / "observations.csv"

# Load the dataset
df = pd.read_csv(data_path)

# Select laboratory observations
lab_df = df[df["CATEGORY"] == "laboratory"].copy()

# Display the number of laboratory observations
print("Laboratory observations:", len(lab_df))

# Check missing values
print("\nMissing values:")
print(lab_df.isna().sum())

# Save the laboratory dataset
output_path = project_root / "data" / "processed" / "laboratory_observations.csv"

lab_df.to_csv(output_path, index=False)

print("\nLaboratory dataset saved successfully!")
# Investigate observations with missing units
missing_units = lab_df[lab_df["UNITS"].isna()]

print("\nObservations with missing units:")
print(missing_units[["CODE", "DESCRIPTION", "VALUE", "TYPE"]].head(20))
# Examine the types of observations with missing units
print("\nTypes of observations with missing units:")
print(missing_units["TYPE"].value_counts())

# Examine the laboratory tests with missing units
print("\nDescriptions of observations with missing units:")
print(missing_units["DESCRIPTION"].value_counts())

# Examine the actual results
print("\nExamples of missing-unit observations:")
print(
    missing_units[["CODE", "DESCRIPTION", "VALUE", "TYPE"]]
    .head(20)
    .to_string(index=False)
)
# Check whether numeric observations have missing units
numeric_missing_units = lab_df[
    (lab_df["TYPE"] == "numeric") &
    (lab_df["UNITS"].isna())
]

print("\nNumeric observations with missing units:", len(numeric_missing_units))
# Check for duplicate observations
duplicate_count = lab_df.duplicated().sum()

print("\nDuplicate observations:", duplicate_count)
# Investigate duplicate observations
duplicates = lab_df[lab_df.duplicated(keep=False)]

print("\nDuplicate records for investigation:")
print(
    duplicates[
        ["DATE", "PATIENT", "ENCOUNTER", "CODE", "DESCRIPTION", "VALUE", "UNITS"]
    ]
    .sort_values(["PATIENT", "DATE"])
    .to_string(index=False)
)
# Quantify duplicate records
print("\nTotal duplicate rows:", lab_df.duplicated().sum())

print(
    "Unique records involved in duplication:",
    duplicates.drop_duplicates().shape[0]
)
# Investigate duplicate groups by patient, encounter, and date

duplicate_groups = (
    duplicates.groupby(
        ["PATIENT", "ENCOUNTER", "DATE"]
    )
    .size()
    .reset_index(name="duplicate_rows")
)

print("\nDuplicate groups:")
print(duplicate_groups)

print("\nNumber of duplicate groups:", len(duplicate_groups))
# Flag exact duplicate laboratory observations

lab_df["is_duplicate"] = lab_df.duplicated(keep="first")

print("\nDuplicate flag summary:")
print(lab_df["is_duplicate"].value_counts())
lab_df.to_csv(output_path, index=False)
# Save the cleaned laboratory dataset with duplicate flags

lab_df.to_csv(output_path, index=False)

print("\nUpdated laboratory dataset saved successfully!")
# Extract unique laboratory codes and descriptions

unique_codes = lab_df[["CODE", "DESCRIPTION"]].drop_duplicates()

unique_codes = unique_codes.sort_values("CODE")

print("\nNumber of unique laboratory codes:", len(unique_codes))

print("\nUnique laboratory codes:")
print(unique_codes.to_string(index=False))
# Identify laboratory codes associated with multiple descriptions

code_description_counts = (
    lab_df.groupby("CODE")["DESCRIPTION"]
    .nunique()
)

codes_with_multiple_descriptions = code_description_counts[
    code_description_counts > 1
]

print("\nCodes associated with multiple descriptions:")
print(codes_with_multiple_descriptions)
# Investigate codes associated with multiple descriptions

problem_codes = codes_with_multiple_descriptions.index

problem_records = lab_df[
    lab_df["CODE"].isin(problem_codes)
][["CODE", "DESCRIPTION", "VALUE", "UNITS"]]

print("\nRecords with conflicting descriptions:")
print(problem_records.drop_duplicates().to_string(index=False))
description_counts = (
    lab_df[lab_df["CODE"] == "6299-2"]
    ["DESCRIPTION"]
    .value_counts()
)

print("\nDescription variations for LOINC 6299-2:")
print(description_counts)
lab_df["STANDARDIZED_DESCRIPTION"] = lab_df["DESCRIPTION"]

lab_df.loc[
    lab_df["CODE"] == "6299-2",
    "STANDARDIZED_DESCRIPTION"
] = "Urea nitrogen [Mass/volume] in Blood"
lab_df["STANDARDIZED_DESCRIPTION"] = lab_df["DESCRIPTION"]

lab_df.loc[
    lab_df["CODE"] == "6299-2",
    "STANDARDIZED_DESCRIPTION"
] = "Urea nitrogen [Mass/volume] in Blood"
print("\nStandardized description check:")

print(
    lab_df[lab_df["CODE"] == "6299-2"]
    [["CODE", "DESCRIPTION", "STANDARDIZED_DESCRIPTION"]]
    .drop_duplicates()
    .to_string(index=False)
)
standardized_description_counts = (
    lab_df.groupby("CODE")["STANDARDIZED_DESCRIPTION"].nunique()
)

remaining_inconsistencies = standardized_description_counts[
    standardized_description_counts > 1
]

print("\nCodes with multiple standardized descriptions:")
print(remaining_inconsistencies)
terminology_audit = (
    lab_df.groupby(["CODE", "STANDARDIZED_DESCRIPTION"])
    .size()
    .reset_index(name="FREQUENCY")
    .sort_values("CODE")
)

print("\nTerminology audit table:")
print(terminology_audit.head(10))
output_path = Path("data/processed/terminology_audit.csv")

output_path.parent.mkdir(parents=True, exist_ok=True)

terminology_audit.to_csv(output_path, index=False)

print(f"\nTerminology audit saved to: {output_path}")   
terminology_audit["LOINC_STATUS"] = "Not yet verified"

terminology_audit["OFFICIAL_LONG_NAME"] = ""

terminology_audit["VALIDATION_SOURCE"] = ""

terminology_audit["VALIDATION_DATE"] = ""

print("\nUpdated terminology audit:")
print(terminology_audit.head(10))
terminology_audit.to_csv(
    "data/processed/terminology_audit.csv",
    index=False
)

print("Updated terminology audit saved!")
print("\nAudit table columns:")
print(terminology_audit.columns.tolist())
# Load official LOINC reference table

loinc_path = Path("data/reference/Loinc.csv")

loinc_df = pd.read_csv(loinc_path, low_memory=False)

print("\nOfficial LOINC table loaded!")
print("Shape:", loinc_df.shape)

print("\nColumns:")
print(loinc_df.columns.tolist())
# Test official LOINC lookup

test_code = "1742-6"

loinc_match = loinc_df[
    loinc_df["LOINC_NUM"] == test_code
]

print("\nLOINC lookup result:")
print(
    loinc_match[
        ["LOINC_NUM", "LONG_COMMON_NAME", "COMPONENT", "SYSTEM", "SCALE_TYP"]
    ]
)
print("\nLOINC lookup result:")

print(
    loinc_match[
        ["LOINC_NUM", "LONG_COMMON_NAME", "COMPONENT", "SYSTEM", "SCALE_TYP"]
    ].to_string(index=False)
)
# Prepare official LOINC reference table

loinc_reference = loinc_df[
    [
        "LOINC_NUM",
        "LONG_COMMON_NAME",
        "COMPONENT",
        "SYSTEM",
        "SCALE_TYP"
    ]
].copy()

print("\nOfficial reference table:")
print(loinc_reference.head())
# Match our terminology audit with official LOINC

terminology_audit = terminology_audit.merge(
    loinc_reference,
    left_on="CODE",
    right_on="LOINC_NUM",
    how="left"
)

print("\nAutomated LOINC matching results:")
print(
    terminology_audit[
        [
            "CODE",
            "STANDARDIZED_DESCRIPTION",
            "LONG_COMMON_NAME",
            "COMPONENT",
            "SYSTEM",
            "SCALE_TYP"
        ]
    ].head(10).to_string(index=False)
)
# Count successful and unsuccessful matches

matched_codes = terminology_audit["LONG_COMMON_NAME"].notna().sum()

unmatched_codes = terminology_audit["LONG_COMMON_NAME"].isna().sum()

total_codes = len(terminology_audit)

print("\nLOINC validation summary:")
print("Total codes:", total_codes)
print("Matched codes:", matched_codes)
print("Unmatched codes:", unmatched_codes)
# Compare dataset descriptions with official LOINC names

terminology_audit["DESCRIPTION_MATCH"] = (
    terminology_audit["STANDARDIZED_DESCRIPTION"]
    == terminology_audit["LONG_COMMON_NAME"]
)

print("\nDescription comparison summary:")
print(terminology_audit["DESCRIPTION_MATCH"].value_counts())
# Identify descriptions that do not exactly match

description_discrepancies = terminology_audit[
    terminology_audit["DESCRIPTION_MATCH"] == False
]

print("\nDescription discrepancies:")
print(
    description_discrepancies[
        [
            "CODE",
            "STANDARDIZED_DESCRIPTION",
            "LONG_COMMON_NAME"
        ]
    ].to_string(index=False)
)
# Classify description discrepancies

discrepancy_types = {
    "2027-1": "Punctuation",
    "2028-9": "Punctuation",
    "20565-8": "Punctuation",
    "57905-2": "Word order / wording",
    "6189-5": "Capitalization",
    "8462-4": "Capitalization"
}

terminology_audit["DISCREPANCY_TYPE"] = (
    terminology_audit["CODE"].map(discrepancy_types)
)

print("\nDiscrepancy classification:")
print(
    terminology_audit[
        terminology_audit["DESCRIPTION_MATCH"] == False
    ][
        ["CODE", "DISCREPANCY_TYPE"]
    ].to_string(index=False)
)
# Summarize discrepancy types

discrepancy_summary = (
    terminology_audit["DISCREPANCY_TYPE"]
    .value_counts()
)

print("\nDiscrepancy summary:")
print(discrepancy_summary)
# Save final terminology audit

terminology_audit.to_csv(
    "data/processed/terminology_audit.csv",
    index=False
)

print("\nFinal terminology audit saved successfully!")
# Update validation tracking fields

terminology_audit["LOINC_STATUS"] = "Matched in LOINC reference"

terminology_audit["VALIDATION_SOURCE"] = (
    "LOINC Table Version 2.83"
)

terminology_audit["VALIDATION_DATE"] = "2026-11-29"
# Update validation tracking fields

terminology_audit["LOINC_STATUS"] = terminology_audit[
    "LONG_COMMON_NAME"
].notna().map({
    True: "Matched in reference",
    False: "Not found in reference"
})

terminology_audit["VALIDATION_SOURCE"] = "LOINC Table v2.83"

terminology_audit["VALIDATION_DATE"] = "2026-11-29"
# Final audit quality checks

print("\nFINAL AUDIT CHECK")

print("Total rows:", len(terminology_audit))

print("\nLOINC status:")
print(terminology_audit["LOINC_STATUS"].value_counts())

print("\nDescription matches:")
print(terminology_audit["DESCRIPTION_MATCH"].value_counts())

print("\nMissing official names:")
print(terminology_audit["LONG_COMMON_NAME"].isna().sum())

print("\nMissing validation sources:")
print(terminology_audit["VALIDATION_SOURCE"].isna().sum())