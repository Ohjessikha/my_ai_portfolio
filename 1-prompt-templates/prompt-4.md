# Prompt 4: Return reliable structured JSON

## Original weak prompt
> Give me the results in JSON.

## Improved prompt
Return only valid JSON matching this schema: {"assignments":[{"response_id":"string","theme":"string"}]}. Each supplied response_id must occur exactly once. The theme must be one of the approved theme names or "Other". Do not include Markdown fences, explanations or additional keys. If you cannot classify an answer confidently, assign "Other". Approved themes: [INSERT LIST]. Input rows: [INSERT ANONYMIZED BATCH].

## Evaluation / measured result
Test whether the result parses as JSON and passes checks for required keys, allowed themes, unique IDs and complete coverage. Record actual validation results for both prompt versions.

### Score record
Use the same input for both prompts. Score each criterion from 1 (poor) to 5 (excellent).

| Criterion | Weak prompt score (1–5) | Improved prompt score (1–5) |
|---|---:|---:|
| Relevance to task | ___ | ___ |
| Clarity and specificity | ___ | ___ |
| Completeness / constraint following | ___ | ___ |
| Output format correctness | ___ | ___ |
| **Total (out of 20)** | ___ | ___ |

**Observation:** [Write what actually changed in the outputs after testing both prompts.]

> Important: Fill in scores and observations only after running both prompts. Do not submit blank scores or invented measurements.
