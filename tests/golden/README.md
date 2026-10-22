# Golden cases

Each `*.yml` file here is one human-checked expectation about a published
change report, in the shape of `schemas/golden_case.schema.json`.
`tests/test_golden.py` validates every case and checks it against `changes/`.
How to record one is in docs/HUMAN_VERIFICATION.md.
