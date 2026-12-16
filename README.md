# My AI Portfolio

## About Me
- **Name:** Ohana Jessikha
- **Course:** Generative AI
- **GitHub username:** Ohjessikkha

> Please verify the spelling of your name, course/batch details and GitHub username before submission.

## About This Portfolio
This repository documents my individual learning and practical work with Generative AI. It includes prompt templates, AI-assisted coding, productivity samples, my individual mini-project and a learning reflection.

## Skills Learned
- Prompt engineering and prompt improvement
- Generative AI concepts and responsible AI use
- Python programming and debugging
- Data handling and analysis with Pandas
- Streamlit application development
- Working with LLM APIs (Groq)
- Testing, output validation and documentation

## Portfolio Contents
1. [Prompt Templates](1-prompt-templates/) – five weak and improved prompts with evaluation scores.
2. [AI Coding](2-ai-coding/) – AI-generated code, a bug identified during testing, corrected code and explanation.
3. [Productivity](3-productivity/) – an AI-assisted summary, email and slide outline, each with verification notes.
4. [Individual AI Mini-Project](4-ai-mini-project/) – Survey Response Theme Analyzer (AI-37).
5. [Learning Reflection](5-reflection.md) – what AI did well, where it failed, what I learned and what I will do differently.

## Individual Mini-Project: Survey Response Theme Analyzer (AI-37)
The project analyzes open-ended survey answers and organizes them into themes, counts and representative quotes.

**Technology stack:** Python, Streamlit, Groq API and Pandas.

**Dataset:** `survey_responses.csv`, with at least 150 rows and the columns `response_id`, `respondent_group`, `question`, `answer` and `satisfaction`.

**Planned/required capabilities:**
- Upload and preview a CSV file, and validate its required columns.
- Calculate satisfaction averages by respondent group using Pandas.
- Use the Groq API to propose 5–8 themes and assign each answer to exactly one approved theme or `Other`.
- Produce a report with one representative quote per theme.
- Display theme frequency by respondent group and allow the tagged data/report to be downloaded.

## Responsible AI
- Do not upload real personal, confidential or identifying survey information.
- Remove identifying details from answers before sending text to an AI service.
- Treat AI-generated themes and assignments as suggestions that require review.
- Manually review a sample of assignments and report the observed agreement.
- Calculate counts, totals, averages and filters with Pandas, not the language model.

## Testing and Evidence
Add actual results to the project documentation after running the application:
- Test at least 10 inputs and record pass/fail in `test-log.md`.
- Include edge cases such as a one-word answer and an answer that could fit two themes.
- Manually check 20 assignments and report the agreement rate.
- Make one prompt change, re-test and record whether it helped.
- Do not claim that tests passed or that the app is deployed unless you have verified it.

## Repository Links
- [Prompt Templates](1-prompt-templates/)
- [AI Coding](2-ai-coding/)
- [Productivity Samples](3-productivity/)
- [AI-37 Mini-Project](4-ai-mini-project/)
- [Reflection](5-reflection.md)
