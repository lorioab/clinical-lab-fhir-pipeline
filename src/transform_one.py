import pandas as pd
import json

labs = pd.read_csv("data/processed/laboratory_observations.csv")

sample = labs[labs["TYPE"] == "text"].iloc[0]

print(sample)


print("\n--- INDIVIDUAL VALUES ---")

print("LOINC code:", sample["CODE"])
print("Test name:", sample["DESCRIPTION"])
print("Result:", sample["VALUE"])
print("Unit:", sample["UNITS"])


# Create our first FHIR Observation
if sample["TYPE"] == "numeric":
    result_value = {
        "valueQuantity": {
            "value": float(sample["VALUE"]),
            "unit": sample["UNITS"],
            "system": "http://unitsofmeasure.org",
            "code": sample["UNITS"]
        }
    }

else:
    result_value = {
        "valueString": sample["VALUE"]
    }

observation = {
    "resourceType": "Observation",
    "status": "final",
    "category": [
    {
        "coding": [
            {
                "system": "http://terminology.hl7.org/CodeSystem/observation-category",
                "code": "laboratory",
                "display": "Laboratory"
            }
        ]
    }
],

    "code": {
        "coding": [
            {
                "system": "http://loinc.org",
                "code": sample["CODE"],
                "display": sample["DESCRIPTION"]
            }
        ],
        "text": sample["DESCRIPTION"]
    },
    "subject": {
    "reference": f"Patient/{sample['PATIENT']}"
},
"encounter": {
    "reference": f"Encounter/{sample['ENCOUNTER']}"
},
"effectiveDateTime": sample["DATE"],
    

**result_value,


}

print("\n--- FHIR RESOURCE ---")
print(json.dumps(observation, indent=2))
with open("output/observation.json", "w") as file:
    json.dump(observation, file, indent=2)

print("\nFHIR Observation saved successfully!")