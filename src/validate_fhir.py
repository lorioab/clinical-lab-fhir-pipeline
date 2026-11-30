import json

# Load our exported FHIR Observations
with open("output/fhir_observations.json", "r") as file:
    observations = json.load(file)

print("Resources loaded:", len(observations))

# Check required fields
required_fields = [
    "resourceType",
    "status",
    "subject",
    "encounter",
    "effectiveDateTime",
    "code"
]

invalid_resources = []

for observation in observations:

    for field in required_fields:

        if field not in observation:
            invalid_resources.append(observation)
            break

print("Resources missing required fields:", len(invalid_resources))
# Check result values
invalid_results = []

for observation in observations:

    if "valueQuantity" not in observation and "valueString" not in observation:
        invalid_results.append(observation)

print("Resources missing result values:", len(invalid_results))
# Check LOINC coding
invalid_loinc = []

for observation in observations:

    coding = observation.get("code", {}).get("coding", [])

    if not coding:
        invalid_loinc.append(observation)
        continue

    if coding[0].get("system") != "http://loinc.org":
        invalid_loinc.append(observation)

    if not coding[0].get("code"):
        invalid_loinc.append(observation)

print("Resources with invalid LOINC structure:", len(invalid_loinc))

# Check result type consistency
invalid_result_types = []

for observation in observations:

    has_quantity = "valueQuantity" in observation
    has_string = "valueString" in observation

    if has_quantity == has_string:
        invalid_result_types.append(observation)

print("Resources with incorrect result type:", len(invalid_result_types))
# Check valid Observation status
valid_statuses = [
    "registered",
    "preliminary",
    "final",
    "amended",
    "corrected",
    "cancelled",
    "entered-in-error",
    "unknown"
]

invalid_status = []

for observation in observations:
    if observation.get("status") not in valid_statuses:
        invalid_status.append(observation)

print("Resources with invalid status:", len(invalid_status))
# Check Patient and Encounter reference formats
invalid_references = []

for observation in observations:
    patient_reference = observation.get("subject", {}).get("reference", "")
    encounter_reference = observation.get("encounter", {}).get("reference", "")

    if not patient_reference.startswith("Patient/"):
        invalid_references.append(observation)

    if not encounter_reference.startswith("Encounter/"):
        invalid_references.append(observation)

print("Resources with invalid references:", len(invalid_references))
# Check for empty Patient and Encounter IDs
empty_references = []

for observation in observations:
    patient_reference = observation.get("subject", {}).get("reference", "")
    encounter_reference = observation.get("encounter", {}).get("reference", "")

    patient_id = patient_reference.replace("Patient/", "")
    encounter_id = encounter_reference.replace("Encounter/", "")

    if not patient_id or not encounter_id:
        empty_references.append(observation)

print("Resources with empty reference IDs:", len(empty_references))
# Check valid date formats
from datetime import datetime

invalid_dates = []

for observation in observations:
    date_value = observation.get("effectiveDateTime", "")

    try:
        datetime.fromisoformat(date_value.replace("Z", "+00:00"))
    except ValueError:
        invalid_dates.append(observation)

print("Resources with invalid dates:", len(invalid_dates))

# Validate FHIR Bundle
with open("output/fhir_bundle.json", "r") as file:
    bundle = json.load(file)

print("\n--- FHIR Bundle Validation ---")

print("Correct resource type:", bundle.get("resourceType") == "Bundle")
print("Correct Bundle type:", bundle.get("type") == "collection")
print("Total matches entries:", bundle.get("total") == len(bundle.get("entry", [])))

invalid_bundle_entries = []

for entry in bundle.get("entry", []):
    if entry.get("resource", {}).get("resourceType") != "Observation":
        invalid_bundle_entries.append(entry)

print("Invalid Bundle entries:", len(invalid_bundle_entries))

# Generate validation report

from datetime import datetime

# Recalculate validation counts
missing_required_count = 0
missing_results_count = 0
invalid_loinc_count = 0
incorrect_result_types_count = 0
invalid_status_count = 0
invalid_references_count = 0
empty_reference_ids_count = 0
invalid_dates_count = 0

required_fields = [
    "resourceType",
    "status",
    "subject",
    "encounter",
    "effectiveDateTime",
    "code"
]

valid_statuses = [
    "registered",
    "preliminary",
    "final",
    "amended",
    "corrected",
    "cancelled",
    "entered-in-error",
    "unknown"
]

for observation in observations:

    # Required fields
    if any(field not in observation for field in required_fields):
        missing_required_count += 1

    # Result values
    if "valueQuantity" not in observation and "valueString" not in observation:
        missing_results_count += 1

    # LOINC structure
    coding = observation.get("code", {}).get("coding", [])

    if (
        not coding
        or coding[0].get("system") != "http://loinc.org"
        or not coding[0].get("code")
    ):
        invalid_loinc_count += 1

    # Result type consistency
    has_quantity = "valueQuantity" in observation
    has_string = "valueString" in observation

    if has_quantity == has_string:
        incorrect_result_types_count += 1

    # Status
    if observation.get("status") not in valid_statuses:
        invalid_status_count += 1

    # References
    patient_reference = observation.get("subject", {}).get("reference", "")
    encounter_reference = observation.get("encounter", {}).get("reference", "")

    if (
        not patient_reference.startswith("Patient/")
        or not encounter_reference.startswith("Encounter/")
    ):
        invalid_references_count += 1

    # Empty reference IDs
    patient_id = patient_reference.replace("Patient/", "", 1)
    encounter_id = encounter_reference.replace("Encounter/", "", 1)

    if not patient_id or not encounter_id:
        empty_reference_ids_count += 1

    # Dates
    date_value = observation.get("effectiveDateTime", "")

    try:
        datetime.fromisoformat(date_value.replace("Z", "+00:00"))
    except (ValueError, AttributeError):
        invalid_dates_count += 1


# Bundle validation counts
bundle_resource_type_valid = bundle.get("resourceType") == "Bundle"
bundle_type_valid = bundle.get("type") == "collection"
bundle_total_valid = bundle.get("total") == len(bundle.get("entry", []))
invalid_bundle_entries_count = sum(
    1
    for entry in bundle.get("entry", [])
    if entry.get("resource", {}).get("resourceType") != "Observation"
)


# Create report
report = f"""
LABORATORY FHIR PIPELINE
VALIDATION REPORT
=================

Total Observations: {len(observations)}

STRUCTURAL VALIDATION
--------------------
Missing required fields: {missing_required_count}
Missing result values: {missing_results_count}
Invalid LOINC structure: {invalid_loinc_count}
Incorrect result types: {incorrect_result_types_count}
Invalid statuses: {invalid_status_count}
Invalid references: {invalid_references_count}
Empty reference IDs: {empty_reference_ids_count}
Invalid dates: {invalid_dates_count}

FHIR BUNDLE VALIDATION
----------------------
Correct resource type: {bundle_resource_type_valid}
Correct Bundle type: {bundle_type_valid}
Total matches entries: {bundle_total_valid}
Invalid Bundle entries: {invalid_bundle_entries_count}

RESULT
------
Custom validation checks completed.
"""


with open("output/validation_report.txt", "w") as file:
    file.write(report)

print("\nValidation report saved successfully!")

# Validate UCUM codes in transformed FHIR Observations

normalized_ph_count = 0
unstandardized_ph_count = 0

for observation in observations:
    quantity = observation.get("valueQuantity")

    if quantity:
        unit_code = quantity.get("code")

        if unit_code == "[pH]":
            normalized_ph_count += 1

        if unit_code == "pH":
            unstandardized_ph_count += 1

print("\n--- UCUM Validation ---")
print("Standardized pH codes [pH]:", normalized_ph_count)
print("Unstandardized pH codes pH:", unstandardized_ph_count)

# Add UCUM validation results to report

with open("output/validation_report.txt", "a") as file:
    file.write(f"""

UCUM VALIDATION
---------------
Standardized pH codes [pH]: {normalized_ph_count}
Unstandardized pH codes pH: {unstandardized_ph_count}

UCUM MAPPING AUDIT
-----------------
Source records normalized from pH to [pH]: 706
Source records already using [pH]: 73
Total standardized [pH] records: 779
Missing source units: 95
Unmapped non-missing units: 0
""")

print("UCUM results added to validation report!")