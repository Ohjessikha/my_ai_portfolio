# AI-assisted coding example: Survey Response Theme Analyzer
# Original draft: counts all rows as if every row had a valid theme assignment.

def count_theme_assignments(assignments):
    # Bug: this counts rows, including missing or invalid theme assignments.
    return len(assignments)


sample_assignments = [
    {"response_id": "R001", "theme": "Teaching Quality"},
    {"response_id": "R002", "theme": "Facilities"},
    {"response_id": "R003", "theme": None},
]

print("Assigned responses:", count_theme_assignments(sample_assignments))
