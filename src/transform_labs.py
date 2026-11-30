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

import pandas as pd
import json

# Load our laboratory dataset
labs = pd.read_csv("data/processed/laboratory_observations.csv")

print("Total laboratory records:", len(labs))
print("Numeric records:", (labs["TYPE"] == "numeric").sum())
print("Text records:", (labs["TYPE"] == "text").sum())
# Create an empty list to store our FHIR Observations
observations = []

# Process each laboratory record
for _, row in labs.iterrows():

    if row["TYPE"] == "numeric":

        ucum_code = unit_mapping.get(row["UNITS"])

        if ucum_code is None:
            raise ValueError(f"Unmapped unit found: {row['UNITS']}")

        result_value = {
            "valueQuantity": {
                "value": float(row["VALUE"]),
                "unit": ucum_code,
                "system": "http://unitsofmeasure.org",
                "code": ucum_code
            }
        }

    else:
        result_value = {
            "valueString": str(row["VALUE"])
        }

    observation = {
        "resourceType": "Observation",
        "status": "final",

        "subject": {
            "reference": f"Patient/{row['PATIENT']}"
        },

        "encounter": {
            "reference": f"Encounter/{row['ENCOUNTER']}"
        },

        "effectiveDateTime": row["DATE"],

        "code": {
            "coding": [{
                "system": "http://loinc.org",
                "code": str(row["CODE"]),
                "display": row["DESCRIPTION"]
            }]
        },

        **result_value
    }

    observations.append(observation)
print("\nFHIR Observations created:", len(observations))
print("\nFHIR Observations created:", len(observations))
print("Transformation complete!")

# Save FHIR Observations as JSON
with open("output/fhir_observations.json", "w") as file:
    json.dump(observations, file, indent=2)

# Create FHIR Bundle
bundle = {
    "resourceType": "Bundle",
    "type": "collection",
    "total": len(observations),
    "entry": []
}

for observation in observations:
    bundle["entry"].append({
        "resource": observation
    })

# Export FHIR Bundle
with open("output/fhir_bundle.json", "w") as file:
    json.dump(bundle, file, indent=2)

print("FHIR Bundle created successfully!")
print("Bundle entries:", len(bundle["entry"]))

print("FHIR JSON file saved successfully!")

# Verify exported JSON file
with open("output/fhir_observations.json", "r") as file:
    exported_observations = json.load(file)

print("Exported resources:", len(exported_observations))
print("First resource type:", exported_observations[0]["resourceType"])
print("Last resource type:", exported_observations[-1]["resourceType"])