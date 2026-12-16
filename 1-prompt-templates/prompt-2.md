# Prompt 2: Assign each answer to exactly one theme

## Original weak prompt
> Put each survey answer into a theme.

## Improved prompt
Classify every supplied survey response into exactly one theme from the approved list, or use "Other" if none fits. Do not create new themes. Return one JSON object per response with response_id and theme. Preserve every response_id exactly once. Do not omit, duplicate or combine responses. If an answer could fit multiple themes, choose the single theme that best represents its main point. Approved themes: [INSERT APPROVED THEMES]. Responses: [INSERT A BATCH OF ANONYMIZED ROWS].

## Evaluation / measured result
Check whether every input response_id appears exactly once, every theme belongs to the approved list or Other, and the JSON parses. Record actual pass/fail counts and compare the weak and improved prompt outputs.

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
