# Slide Outline: Survey Response Theme Analyzer

## Slide 1 – Project Title
- Survey Response Theme Analyzer
- Assignment ID: AI-37
- Generative AI mini-project

## Slide 2 – Problem
- Open-ended survey answers are time-consuming to review manually.
- Repeated ideas can be difficult to identify across many responses.
- Survey owners need a structured view of feedback.

## Slide 3 – Objective
- Identify 5–8 themes from survey answers.
- Assign every answer to exactly one approved theme or `Other`.
- Produce theme counts and representative quotes.

## Slide 4 – Dataset
- File: `survey_responses.csv`
- Minimum: 150 rows
- Columns: `response_id`, `respondent_group`, `question`, `answer`, `satisfaction`

## Slide 5 – Technology Stack
- Python
- Streamlit
- Groq API
- Pandas

## Slide 6 – Workflow
1. Upload and preview CSV.
2. Validate required columns.
3. Calculate group satisfaction averages with Pandas.
4. Propose themes using a sample of answers.
5. Assign answers in batches and validate JSON.
6. Generate report and visualizations.

## Slide 7 – Outputs
- Theme report with one quote per theme.
- Theme frequency chart by respondent group.
- Theme-tagged response table.
- Downloadable report.

## Slide 8 – Testing and Responsible AI
- Test at least 10 inputs and record pass/fail.
- Include a one-word answer and an answer that could fit two themes.
- Manually check 20 assignments and report agreement.
- Make one prompt change and retest.
- Remove identifying details and do not upload confidential data.

## What I verified
I checked the outline against the AI-37 assignment brief. Update the slides to reflect the features you have actually implemented and tested; label planned features as planned rather than completed.
