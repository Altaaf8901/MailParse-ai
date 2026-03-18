# MailParse AI

MailParse AI is a Python-based local AI parsing project that converts raw email text into structured JSON and validates that output against a strict schema.

## Phase 1 Status
Completed through Checkpoint 3:
- Checkpoint 1: raw email -> JSON extraction
- Checkpoint 2: schema validation
- Checkpoint 3: end-to-end accepted/rejected flow

## Current Files
- checkpoint1_email_to_json.py
- checkpoint2_schema_validation.py
- checkpoint3_end_to_end_flow.py

## Tech Stack
- Python 3
- Ollama
- requests

## Run
Use the project virtual environment:

    ./.venv/bin/python checkpoint1_email_to_json.py
    ./.venv/bin/python checkpoint2_schema_validation.py
    ./.venv/bin/python checkpoint3_end_to_end_flow.py

## Notes
- The project uses a local Ollama model.
- Validation enforces the MailParsePhase1ExtractionV1 schema.
- End-to-end flow returns either accepted or rejected results.
