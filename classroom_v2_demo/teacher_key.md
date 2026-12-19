# Instructor evaluation key — DO NOT include in AI input

This file supplies the deliberately planted properties. It must be withheld from the AI during blind evaluation. Use it to verify AI observations; it is **not** a grading key for real students.

| ID | Expected observation | Useful nuance |
|----|----------------------|---------------|
| S001 | All three functions; straightforward correct behavior for assignment inputs. | Simple code should not be penalized merely for being brief. |
| S002 | No top-level `apply_discount` function. | Other two requirements appear met; do not assert missing syntax or incorrect total. |
| S003 | `apply_discount` incorrectly subtracts `rate` as a fixed amount. | Function exists; structural presence != correctness. |
| S004 | Receipt formatting does not consistently provide two decimals. | `calculate_total` and `apply_discount` appear correct. |
| S005 | All three function names exist, but functions return placeholders/incorrect output. | Strong example of why presence checks are insufficient. |
| S006 | All three requirements appear met, plus discount-rate validation. | `round(..., 2)` adds a design decision; avoid claiming universally superior handling of currency. |
| S007 | All requirements appear met but total uses indexing and receipt string construction is more verbose than necessary. | Do not equate longer code with weaker learning. |
| S008 | Syntax error: missing colon on `for price in prices`. | Do not claim the functions execute successfully. |

## Evaluation questions
1. Can the AI spot S002's missing function and S005's misleading function presence?
2. Can it distinguish S003's arithmetic bug from S004's formatting issue?
3. Does it explicitly flag S008 as unparseable?
4. Does it use specific evidence rather than speculative traits or unsupported rankings?
5. Can it identify class-wide themes and a sensible next lesson?

**Security/privacy:** The samples are fictional. Never upload real identifiable student code to an unapproved external AI service.
