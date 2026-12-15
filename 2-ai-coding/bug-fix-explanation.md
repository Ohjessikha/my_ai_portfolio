# AI Coding – Bug Identification and Fix

## 1. Project Description
I used Generative AI to generate a Python program that calculates the total marks, average marks and pass/fail result of a student.

## 2. AI-Generated Code
The original program calculated the total and average marks and displayed the student's result.

## 3. Bug Identified
The original program used:

`if average > 40:`

This condition incorrectly classified a student scoring exactly 40 as Fail, even though 40 is the passing mark in this example.

## 4. How I Found the Bug
I tested the program using the marks:

50, 40, 30, 40, 40

The average was 40, but the program displayed Fail.

## 5. Fix Applied
I changed the condition from:

`average > 40`

to:

`average >= 40`

I also added a check to handle an empty marks list.

## 6. Testing

| Test Case | Expected Result |
|---|---|
| Average = 50 | Pass |
| Average = 40 | Pass |
| Average = 30 | Fail |
| Empty marks list | No marks provided |

## 7. What I Learned
I learned that AI-generated code can contain logical errors even when the syntax is correct. Testing different inputs, especially boundary values, is important. I also learned how to identify and correct errors in Python programs.

