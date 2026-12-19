from analyzer.class_insights import build_class_analysis_prompt
from analyzer.class_insights import strip_python_comments

def test_build_class_analysis_prompt():
    assignment = "Create a Python checkout calculator."

    submissions = [
        {
            "submission_id": "S001",
            "code": "def total(price): return price * 2"
        },
        {
            "submission_id": "S002",
            "code": "print('Hello')"
        }
    ]

    prompt = build_class_analysis_prompt(
        assignment,
        submissions
    )

    assert assignment in prompt
    assert "S001" in prompt
    assert "S002" in prompt
    assert "def total(price)" in prompt
    assert "instructional priorities" in prompt

def test_strip_python_comments():
    code = '''
# This is a hint about the student's mistake
message = "Price #1"
total = 100  # Incorrect calculation
print(message)
'''

    cleaned = strip_python_comments(code)

    assert "This is a hint" not in cleaned
    assert "Incorrect calculation" not in cleaned
    assert '"Price #1"' in cleaned
    assert "total = 100" in cleaned
    assert "print(message)" in cleaned