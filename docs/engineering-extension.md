# Add separate versioned structured-output contract evaluator

This separate evaluator checks strict JSON objects against explicit flat field/type contracts, fingerprints the contract set, and diagnoses missing, extra and mistyped fields. It is not full JSON Schema, semantic scoring or live model evaluation. Run python structured_contracts.py --contracts contracts.json --responses responses.json --output report.json. Original MIT attribution and evaluator remain untouched. Personal exercise: design five practical contracts and collect responses from two models; explain the difference between syntactic compliance and correctness.

AI-assisted draft; validation and ownership exercise pending. Run existing unittest discovery. No new empirical results claimed.
