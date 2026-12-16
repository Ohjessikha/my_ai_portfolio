# AI Coding: Bug Identification and Fix

## Project context
This small Python example supports the AI-37 Survey Response Theme Analyzer. The project requirement says every uploaded answer must be assigned to exactly one approved theme or `Other`, and the total number of assignments must be checked against the uploaded answers.

## AI-generated code
The original draft used `len(assignments)` as the number of assigned responses.

## Bug identified
`len()` counts every row, even if the theme value is missing or invalid. Therefore, it can report that all responses were assigned when some responses have no valid theme.

## How to reproduce the issue
Run `ai_generated_code.py`. Its sample has three rows, but one row has `theme: None`. The original function still reports three assigned responses.

## Fix
The corrected example checks that:
- a response ID exists;
- the response ID has not already appeared;
- the theme is in the approved theme set or is `Other`.

It counts only valid, unique assignments.

## How I checked the fix
Run `corrected_code.py`. For the supplied sample, it should report two valid assignments. Also test a missing ID, a duplicate ID, an unknown theme and an `Other` assignment.

## Learning
I learned that AI-generated code can produce plausible but incorrect totals. I should validate data and test edge cases rather than assuming that a program is correct because it runs.

> This is a focused coding example, not the complete Streamlit/Groq application. Run it yourself and record any changes or additional tests you perform.
