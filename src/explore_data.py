import pandas as pd
from pathlib import Path

# Locate the project directory
project_root = Path(__file__).resolve().parents[1]

# Locate the observations CSV file
data_path = project_root / "data" / "raw" / "observations.csv"

# Load the CSV file
df = pd.read_csv(data_path)

# Display the first 5 rows
print(df.head())

# Display the number of rows and columns
print(df.shape)

# Display column names
print(df.columns)

# Display information about the dataset
df.info()
print("\nObservation categories:")
print(df["CATEGORY"].value_counts(dropna=False))
# Filter laboratory observations
lab_df = df[df["CATEGORY"] == "laboratory"]

# Display the number of laboratory records
print("\nLaboratory records:")
print(lab_df.shape)

# Display the first 5 laboratory records
print(lab_df.head())
# Count the different Laboratory tests
print("\nMost common laboratory tests:")
print(lab_df["DESCRIPTION"].value_counts().head(20))
# Examine Laboratory test descriptions and their codes
print('\nLaboratory tests and codes:')
print(
    lab_df.groupby(["DESCRIPTION", "CODE"])
    .size()
    .sort_values(ascending=False)
    .head(20)
)
# Count unique laboratory codes
print("\nNumber of unique laboratory codes:")
print(lab_df["CODE"].nunique())

# Check for missing codes
print("\nMissing laboratory codes:")
print(lab_df["CODE"].isna().sum())

# Show the most common codes
print("\nMost common laboratory codes:")
print(lab_df["CODE"].value_counts().head(20))
print("Unique laboratory codes:", lab_df["CODE"].nunique())
print("Missing laboratory codes:", lab_df["CODE"].isna().sum())
print("Missing descriptions:", lab_df["DESCRIPTION"].isna().sum())
print("\nLaboratory result types:")
print(lab_df["TYPE"].value_counts())

print("\nSample laboratory values:")
print(lab_df["VALUE"].value_counts().head(20))
print("\nLaboratory result types:")
print(lab_df["TYPE"].value_counts(dropna=False))
print("\nSample laboratory records:")
print(lab_df[["DESCRIPTION", "CODE", "VALUE", "UNITS", "TYPE"]].head(20))
print("\nLaboratory result types:")
print(lab_df["TYPE"].value_counts(dropna=False))
print("\nMissing units by result type:")
print(
    lab_df.groupby("TYPE")["UNITS"]
    .apply(lambda x: x.isna().sum())
)

print("\nMissing units by type:")
print(
    pd.crosstab(
        lab_df["TYPE"],
        lab_df["UNITS"].isna(),
        margins=True
    )
)
missing_units = lab_df[
    lab_df["UNITS"].isna()
]

print("\nLaboratory observations with missing units:")
print(
    missing_units[
        ["DESCRIPTION", "CODE", "VALUE", "TYPE", "UNITS"]
    ].head(20)
)

print("\nDescriptions with missing units:")
print(missing_units["DESCRIPTION"].value_counts())
code_description_check = (
    lab_df.groupby("CODE")["DESCRIPTION"]
    .nunique()
)

print("\nCodes associated with multiple descriptions:")
print(code_description_check[code_description_check > 1])

print("\nNumber of codes with multiple descriptions:")
print((code_description_check > 1).sum())
print("\nRecords associated with code 6299-2:")
print(
    lab_df[lab_df["CODE"] == "6299-2"][
        ["CODE", "DESCRIPTION", "VALUE", "UNITS"]
    ].drop_duplicates()
)
lab_df["DESCRIPTION"].str.lower()
# Select 5 numeric laboratory observations
numeric_sample = lab_df[lab_df["TYPE"] == "numeric"].head(5)

# Select 5 text laboratory observations
text_sample = lab_df[lab_df["TYPE"] == "text"].head(5)

# Combine the samples
sample_df = pd.concat([numeric_sample, text_sample])

# Display the sample
print("\nSample dataset for FHIR transformation:")
print(
    sample_df[
        ["DATE", "PATIENT", "CODE", "DESCRIPTION", "VALUE", "UNITS", "TYPE"]
    ]
)
# Save the sample dataset
output_path = project_root / "data" / "processed" / "sample_lab_observations.csv"

sample_df.to_csv(output_path, index=False)

print(f"\nSample dataset saved to: {output_path}")
print(
    sample_df[
        ["DATE", "PATIENT", "ENCOUNTER", "CODE",
         "DESCRIPTION", "VALUE", "UNITS", "TYPE"]
    ].to_string(index=False)
)