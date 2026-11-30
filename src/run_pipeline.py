import subprocess
import sys

pipeline_steps = [
    "src/clean_data.py",
    "src/audit_units.py",
    "src/transform_labs.py",
    "src/validate_fhir.py"
]

print("=" * 50)
print("LABORATORY FHIR PIPELINE")
print("=" * 50)

for step in pipeline_steps:
    print(f"\nRunning: {step}")
    subprocess.run([sys.executable, step], check=True)

print("\n" + "=" * 50)
print("PIPELINE COMPLETED SUCCESSFULLY!")
print("=" * 50)