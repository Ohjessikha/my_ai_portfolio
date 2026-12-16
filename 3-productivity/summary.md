# AI-Generated Summary: Survey Response Theme Analyzer

## Overview
The AI-37 Survey Response Theme Analyzer is designed to turn open-ended survey answers into themes, counts and representative quotes. It helps survey owners review feedback more quickly than manually coding every response.

## Dataset
The assignment specifies a CSV file named `survey_responses.csv` with at least 150 rows and these columns:
- `response_id`: unique response identifier
- `respondent_group`: Student, Staff or Parent
- `question`: survey question
- `answer`: open-ended answer text
- `satisfaction`: score from 1 to 5

## Main workflow
1. Upload and preview the CSV in a Streamlit interface.
2. Validate that the required columns are present and the file is not empty.
3. Use Pandas to calculate satisfaction averages by respondent group.
4. Ask the Groq API to propose 5–8 themes from a sample of answers.
5. Assign every answer to exactly one approved theme or `Other`, in batches, using JSON output.
6. Create a report with one representative quote per theme.
7. Display theme frequency by respondent group and a theme-tagged table, with report download.

## Important project rules
All counts, totals, averages and filters must be computed using Pandas, not the language model. Only send the rows and columns needed for each prompt, not the entire CSV. The total number of assigned rows must equal the number of uploaded answers.

## Conclusion
The project combines data processing with a language model to organize qualitative survey feedback into a structured report.

## What I verified
I compared this summary with the AI-37 assignment brief and checked the objective, dataset columns, workflow and technical constraints. I have not claimed that the application is implemented, deployed or tested unless those steps have actually been completed.
