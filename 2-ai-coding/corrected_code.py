# Corrected example: count only valid theme assignments
# In the full project, allowed themes should come from the approved AI theme list.

def count_valid_theme_assignments(assignments, approved_themes):
    valid_count = 0
    seen_response_ids = set()

    for item in assignments:
        response_id = item.get("response_id")
        theme = item.get("theme")

        # Ignore missing IDs, duplicate IDs and missing/unknown themes.
        if not response_id or response_id in seen_response_ids:
            continue
        if theme not in approved_themes and theme != "Other":
            continue

        seen_response_ids.add(response_id)
        valid_count += 1

    return valid_count


sample_assignments = [
    {"response_id": "R001", "theme": "Teaching Quality"},
    {"response_id": "R002", "theme": "Facilities"},
    {"response_id": "R003", "theme": None},
]

approved_themes = {"Teaching Quality", "Facilities", "Course Content"}

print(
    "Valid assigned responses:",
    count_valid_theme_assignments(sample_assignments, approved_themes)
)
