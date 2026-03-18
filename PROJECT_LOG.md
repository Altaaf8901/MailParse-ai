# MailParse AI Project Log

## Current Status
Phase 1 core pipeline complete through Checkpoint 3

## Completed
- Checkpoint 1: consistent email-to-JSON extraction
- Checkpoint 2: schema validation
- Checkpoint 3: end-to-end accepted/rejected flow

## Important Rules
- `action_requested` must not be empty
- use `"none"` when no action exists
- rejected outputs do not include partial parsed_output

## Latest Result
- accepted path confirmed
- rejected path confirmed through real extraction -> validation failure

## Next
- refactor checkpoint scripts into reusable modules
- prepare Phase 2 structure
- push project to GitHub
