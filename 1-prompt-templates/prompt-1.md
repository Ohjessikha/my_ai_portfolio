# Prompt 1: Survey response theme discovery

## Original weak prompt
> Look at these survey answers and tell me what they are about.

## Improved prompt
You are assisting with qualitative survey analysis. Read only the anonymized sample answers provided below. Propose 5–8 concise, mutually distinguishable themes that reflect recurring ideas in the answers. For each theme, provide a short name and a one-sentence definition. Do not invent themes unsupported by the answers. If the sample is too small or unclear, say so. Return valid JSON with this structure: {"themes":[{"theme":"...","definition":"..."}]}. Answers: [PASTE A SMALL ANONYMIZED SAMPLE HERE]

## Evaluation / measured result
Evaluate the weak and improved prompt using the same anonymized sample. Score each output from 1–5 for relevance, clarity, coverage and whether it avoids unsupported themes. Record the actual scores after running both prompts; do not treat example scores as measured results.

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
