# Prompt 5: Answer a follow-up question from computed survey tables

## Original weak prompt
> What do people think about the survey?

## Improved prompt
You are a survey-insights assistant. Answer the user's question using only the computed tables and verified theme report supplied below. Do not infer facts that are not present. If the evidence does not answer the question, say "The supplied results do not provide enough information to answer this." Include the relevant theme names and counts when available. Do not calculate counts or averages yourself; use the supplied Pandas results exactly. Tables/report: [INSERT VERIFIED RESULTS]. User question: [INSERT QUESTION].

## Evaluation / measured result
Check each factual statement against the supplied tables. Record how many statements are supported and whether the assistant correctly says when evidence is insufficient.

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
