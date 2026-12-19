import streamlit as st
from analyzer.uploads import analyze_uploads
from pathlib import Path
from analyzer.class_insights import (
    build_class_analysis_prompt,
    strip_python_comments,
)
from openai import OpenAI

st.set_page_config(
    page_title="Python Classroom Code Analyzer",
    layout="wide",
)

st.title("Python Classroom Code Analyzer")
st.subheader("Version 1.0 — Classroom Submission Analysis")

st.write(
    "Analyze Python submissions for syntax errors, "
    "code structure, potential identifying information, "
    "and code similarity — without executing submitted code."
)
uploaded_files = st.file_uploader(
    "Upload Python submissions",
    type=["py"],
    accept_multiple_files=True,
    help="For testing, upload synthetic Python submissions only.",
)

uploaded_files = sorted(
    uploaded_files,
    key=lambda file: file.name.casefold()
)

# Version 2.0 — AI Class Insights demonstration
st.divider()

with st.expander("AI Class Insights — Synthetic Demonstration", expanded=True):

    st.caption(
        "This is a reviewed example report for eight synthetic "
        "Python submissions. It is not generated from current uploads."
    )

    report_path = (
        Path(__file__).parent
        / "classroom_v2_demo"
        / "classroom_checkout_analysis.md"
    )

    if report_path.exists():
        report_text = report_path.read_text(encoding="utf-8")

        st.markdown(report_text)

        st.download_button(
            "Download Class Analysis Report",
            data=report_text,
            file_name="classroom_analysis.md",
            mime="text/markdown"
        )
    else:
        st.warning("Demonstration report not found.")

if not uploaded_files:
    st.info(
        "Upload one or more Python files to begin analysis."
    )
    st.stop()

try:
    results, similar_pairs = analyze_uploads(uploaded_files)
except ValueError as error:
    st.error(str(error))
    st.stop()


# Display class summary
st.metric("Submissions Analyzed", len(results))


# Private reference for matching submission IDs to filenames
with st.expander(
    "Submission ID reference (private — do not screenshot)"
):
    filename_mapping = [
        {
            "Submission ID": f"S{index:03d}",
            "Uploaded filename": uploaded_file.name,
        }
        for index, uploaded_file in enumerate(
            uploaded_files, start=1
        )
    ]

    st.dataframe(
        filename_mapping,
        hide_index=True,
        width="stretch",
    )

st.subheader("Syntax & Privacy")

# Count submissions requiring privacy review
privacy_count = sum(
    result["privacy_review_required"]
    for result in results
)

if privacy_count > 0:
    st.warning(
        f"Privacy review required: {privacy_count} "
        f"submission(s) contain possible identifying information."
    )
else:
    st.success("No email addresses or student IDs detected "
               "by the current checks.")

# Display syntax and privacy results
syntax_columns = [
    "submission_id",
    "valid",
    "line",
    "message",
    "privacy_flags",
    "privacy_review_required",
]

syntax_results = [
    {column: result[column] for column in syntax_columns}
    for result in results
]

st.dataframe(syntax_results, hide_index=True, width="stretch")

# Display code structure results
st.subheader("Code Structure")

structure_columns = [
    "submission_id",
    "if_branches",
    "for_loops",
    "while_loops",
    "functions",
]

structure_results = [
    {column: result[column] for column in structure_columns}
    for result in results
]

st.dataframe(structure_results, hide_index=True, width="stretch")


# Analyze similarities between student submissions
st.subheader("Code Similarity Analysis")

st.metric("Similar Submission Pairs", len(similar_pairs))

if similar_pairs:
    st.dataframe(
        similar_pairs,
        hide_index=True,
        width="stretch",
    )
else:
    st.success("No exact or normalized matches detected.")

st.caption(
    "Similarity findings are for teacher review only. "
    "They are not evidence of plagiarism."
)

st.info(
    "Use synthetic submissions only. "
    "Generating an AI report sends the prepared code "
    "to the OpenAI API. Uploaded code is never executed."
)

# Version 2.0 — Dynamic Class Analysis
st.divider()
st.subheader("AI Class Insights — Current Submissions")

st.caption(
    "Prepare a whole-class analysis using uploaded Python "
    "submissions and verified static analysis. "
    "Synthetic submissions only."
)

assignment_path = (
    Path(__file__).parent
    / "classroom_v2_demo"
    / "assignment.md"
)

default_assignment = (
    assignment_path.read_text(encoding="utf-8")
    if assignment_path.exists()
    else ""
)

assignment = st.text_area(
    "Assignment Requirements",
    value=default_assignment,
    height=180
)

if st.button("Prepare Class Analysis"):
    if not assignment.strip():
        st.error("Please enter assignment requirements.")

    elif privacy_count > 0:
        st.error(
            "Privacy warnings detected. Review the "
            "submissions before preparing AI analysis."
        )

    else:
        submissions = []

        for uploaded_file, result in zip(
            uploaded_files, results
        ):
            code = uploaded_file.getvalue().decode(
                "utf-8-sig"
            )

            submissions.append({
                "submission_id": result["submission_id"],
                "code": strip_python_comments(code),
                "verified_analysis": result
            })

        prompt = build_class_analysis_prompt(
            assignment,
            submissions
        )

        st.session_state["class_prompt"] = prompt

        st.success(
            f"Prepared {len(submissions)} submissions."
        )

if "class_prompt" in st.session_state:
    st.download_button(
        "Download AI Analysis Request",
        data=st.session_state["class_prompt"],
        file_name="class_analysis_request.txt",
        mime="text/plain"
    )

    st.divider()

    synthetic_only = st.checkbox(
        "I confirm these are synthetic submissions, "
        "not real student work."
    )

    if st.button("Generate AI Class Report"):
        if not synthetic_only:
            st.warning("Confirm synthetic data before continuing.")

        elif privacy_count > 0:
            st.error("Privacy warnings must be resolved first.")

        else:
            try:
                client = OpenAI(
                    api_key=st.secrets[
                        "CODE_ANALYZER_OPENAI_API_KEY"
                    ],
                    timeout=90.0
                )

                with st.spinner("Generating class analysis..."):
                    response = client.responses.create(
                        model="gpt-6.1-terra",
                        input=st.session_state["class_prompt"],
                        max_output_tokens=2500,
                        store=False
                    )

                st.session_state["ai_class_report"] = (
                    response.output_text
                )

            except Exception as error:
                st.error(
                    f"API request failed: {type(error).__name__}"
                )

    if "ai_class_report" in st.session_state:
        st.subheader("AI-Generated Class Report")

        st.markdown(st.session_state["ai_class_report"])

        st.download_button(
            "Download AI Report",
            data=st.session_state["ai_class_report"],
            file_name="ai_class_report.md",
            mime="text/markdown"
        )

    