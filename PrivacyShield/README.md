# PrivacyShield
A beginner-friendly privacy and cybersecurity portfolio project using fictional data and Python's standard library.

## Objective
Identify possible personal information, assess risks, and verify file integrity for a fictional small online shop. This is an educational prototype, not a compliance certification or production security tool.

## Quick start
Install Python 3.10 or newer. Open a terminal in this folder. No external packages are required.

```sh
python scripts/pii_scanner.py sample-data/synthetic_records.csv
python scripts/risk_calculator.py 4 5
python scripts/file_integrity_checker.py sample-data/synthetic_records.csv
python scripts/password_strength_checker.py
python -m unittest discover -s tests -v
```
On some systems use `python3` instead of `python`. For the password demo, enter a made-up password, never a real one. The scanner prints counts rather than personal values. The integrity tool prints a SHA-256 digest; compare it with a trusted baseline to detect changes.

## Expected demo results
The sample contains 2 email and 2 US-style phone matches. Risk score 4 × 5 = 20 (High). The hash is a 64-character hexadecimal string.

## Project map
- `documentation/`: fictional case study, threat model, privacy assessment and framework mapping.
- `policies/`: example governance and incident response documents.
- `scripts/`: four small defensive tools.
- `templates/`: editable risk register, data inventory and audit materials.
- `sample-data/`: fictional records only.
- `tests/`: automated checks.

## Limitations
Regex matches can be wrong or incomplete; the password checker is a basic educational heuristic, not a strength estimator. Hashes alone do not authenticate files. Risk scores are subjective. No live systems were assessed.

## Learning exercise
Run the scanner, review the risk register, and change a copy of the sample CSV to observe a different hash. Record your actual results in `documentation/demo-log.md` before presenting the project as your own work.

## License
MIT. See LICENSE; replace the copyright placeholder before publishing.
