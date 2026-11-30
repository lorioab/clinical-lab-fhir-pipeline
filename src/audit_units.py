import pandas as pd

labs = pd.read_csv("data/processed/laboratory_observations.csv")

# Get unique units
unique_units = labs["UNITS"].dropna().unique()

print("\nUnique laboratory units:")
print("-----------------------")

for i, unit in enumerate(sorted(unique_units), start=1):
    print(f"{i}. {unit}")

# UCUM unit mapping
unit_mapping = {
    "%": "%",
    "/[HPF]": "/[HPF]",
    "10*3/uL": "10*3/uL",
    "10*6/uL": "10*6/uL",
    "U/L": "U/L",
    "[pH]": "[pH]",
    "fL": "fL",
    "g/dL": "g/dL",
    "kU/L": "kU/L",
    "mL/min": "mL/min",
    "mL/min/{1.73_m2}": "mL/min/{1.73_m2}",
    "m[IU]/L": "m[IU]/L",
    "mg/dL": "mg/dL",
    "mg/g": "mg/g",
    "mm[Hg]": "mm[Hg]",
    "mmol/L": "mmol/L",
    "ng/L": "ng/L",
    "ng/mL": "ng/mL",
    "pH": "[pH]",
    "pg": "pg",
    "pg/mL": "pg/mL",
    "s": "s",
    "ug/L": "ug/L",
    "ug/dL": "ug/dL",
    "{INR}": "{INR}",
    "{SG}": "{SG}",
    "{nominal}": "{nominal}",
    "{presence}": "{presence}"
}

# Apply UCUM mapping
labs["UCUM_CODE"] = labs["UNITS"].map(unit_mapping)

# Identify missing and unmapped units
missing_units = labs[labs["UNITS"].isna()]

unmapped_units = labs[
    labs["UNITS"].notna() & labs["UCUM_CODE"].isna()
]

# Identify normalized units
normalized_units = labs[
    labs["UNITS"].notna() &
    (labs["UNITS"] != labs["UCUM_CODE"])
]

print("\n--- UCUM Mapping Audit ---")
print("Total laboratory records:", len(labs))
print("Mapped records:", labs["UCUM_CODE"].notna().sum())
print("Missing source units:", len(missing_units))
print("Unmapped non-missing units:", len(unmapped_units))
print("Units normalized:", len(normalized_units))

print("\nUnmapped units:")
for unit in unmapped_units["UNITS"].unique():
    print(unit)

print("\nNormalization examples:")
for _, row in normalized_units[["UNITS", "UCUM_CODE"]].drop_duplicates().iterrows():
    print(f"{row['UNITS']} -> {row['UCUM_CODE']}")

print("Source records with pH unit:", (labs["UNITS"] == "pH").sum())
print("Source records with pH unit:", (labs["UNITS"] == "pH").sum())
print("Source records already using [pH]:", (labs["UNITS"] == "[pH]").sum())