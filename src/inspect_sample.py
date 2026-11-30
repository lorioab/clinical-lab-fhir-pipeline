import pandas as pd

labs = pd.read_csv("data/processed/laboratory_observations.csv")

sample = labs[labs["CODE"] == "2093-3"].head(1)

print("\nOUR SELECTED LABORATORY RECORD:\n")

print(sample[[
    "DATE",
    "PATIENT",
    "ENCOUNTER",
    "CODE",
    "DESCRIPTION",
    "VALUE",
    "UNITS",
    "TYPE"
]].to_string(index=False))