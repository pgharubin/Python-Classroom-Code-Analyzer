from pathlib import Path
from analyzer.class_insights import (
    build_class_analysis_prompt,
    strip_python_comments,
)
from analyzer.batch import analyze_source

# Locate our synthetic classroom
folder = Path(__file__).parent / "classroom_v2_demo"

# Read the assignment instructions
assignment = (folder / "assignment.md").read_text(
    encoding="utf-8"
)

# Read all eight synthetic student submissions
files = sorted((folder / "submissions").glob("S[0-9][0-9][0-9].py"))

assert len(files) == 8, "Expected eight synthetic submissions"

submissions = []

for file in files:
    submission_id = file.stem

    original_code = file.read_text(
        encoding="utf-8-sig"
    )

    # Obtain verified static analysis results
    verified_analysis = analyze_source(
        original_code,
        submission_id
    )

    # Remove comments for our blind AI evaluation
    cleaned_code = strip_python_comments(
        original_code
    )

    submissions.append({
        "submission_id": submission_id,
        "code": cleaned_code,
        "verified_analysis": verified_analysis
    })

# Build the AI analysis request
prompt = build_class_analysis_prompt(
    assignment,
    submissions
)

# Save the request for evaluation
output = folder / "class_analysis_prompt_verified.txt"
output.write_text(prompt, encoding="utf-8")

print(f"Prepared {len(submissions)} submissions for analysis.")
print(f"Prompt length: {len(prompt):,} characters.")
print(f"Saved to: {output}")