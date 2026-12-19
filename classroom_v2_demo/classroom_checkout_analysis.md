# Classroom Python Submission Analysis
**Assignment:** Checkout Calculator · **Level:** Grade 10/11 introductory Python · **Class size:** 8 synthetic submissions

## 1. Executive summary
Seven of eight submissions are syntactically valid. Six of those seven contain all three required top-level functions. S001 and S007 appear to meet all core requirements without a qualification from static inspection; S006 meets the example behavior and demonstrates useful extension techniques, but its extra rounding introduces a potential contract mismatch for general numeric inputs. The principal instructional needs are completing function contracts, translating percentage discounts into arithmetic, and formatting monetary strings independently of numeric calculations.

## 2. Verified class statistics
The supplied analyzer results are authoritative for syntax and structure. Metrics for S008 are unavailable and excluded from structural totals, not treated as zero.

| Metric | Verified result |
|---|---:|
| Syntactically valid | 7/8 (87.5%) |
| Syntactically invalid | 1/8 (12.5%) |
| Valid submissions with all 3 required top-level functions (names checked visually) | 6/7 (85.7%); 6/8 overall (75%) |
| Valid submissions with 2 functions | 1/7 (14.3%) |
| Total functions across valid submissions | 20 |
| Average functions per valid submission | 20/7 ≈ 2.86 |
| Valid submissions using for loops | 3/7 (42.9%); 3 loops |
| Valid submissions using if branches | 1/7 (14.3%); 2 branches |
| Valid submissions using while loops | 0/7 (0%); 0 loops |
| Privacy flags / submissions requiring privacy review | 0 flags; 0/8 requiring review |

S008 has three visible intended top-level function declarations in its source. Thus seven of eight files visibly declare all three names, but only six have all three in syntax-valid code. No verified structure counts are available for S008.

## 3. Submission-level findings
All behavior assessments below are static interpretations of source, not executed test results.

| ID | Verified syntax / function count | Total | Discount | Receipt |
|---|---|---|---|---|
| S001 | Valid / 3 | Appears correct | Appears correct | Appears correct |
| S002 | Valid / 2 | Appears correct | Missing | Appears correct |
| S003 | Valid / 3 | Appears correct | Incorrect formula | Appears correct |
| S004 | Valid / 3 | Appears correct | Appears correct | Formatting defect |
| S005 | Valid / 3 | Incorrect for nonzero sums | Incorrect for positive discounts on nonzero totals | Incorrect |
| S006 | Valid / 3 | Appears correct | Correct example; rounding caveat | Appears correct |
| S007 | Valid / 3 | Appears correct | Appears correct | Appears correct |
| S008 | Invalid / unavailable | Not assessable as runnable | Not assessable as runnable | Not assessable as runnable |

- **S001:** `sum(prices)` handles empty inputs naturally; `total * (1 - rate)` correctly expresses the proportional discount; `f"Total: ${total:.2f}"` supplies required formatting. Clear, concise decomposition. Validation is optional.
- **S002:** `total = 0`, `for price in prices:`, and `total += price` form a sensible accumulator; the receipt uses the required f-string. No `apply_discount` declaration exists. This is an incomplete submission, not evidence that the student cannot calculate percentages. Ask them to implement and test the missing contract.
- **S003:** `sum(prices)` and the receipt f-string appear correct. `return total - rate` subtracts the rate as an absolute amount; for (100, 0.20), the expression is 99.8 rather than 80 by inspection. Possible confusion between percentage rate and discount amount; confirm through discussion.
- **S004:** The accumulator `amount += item` and `total * (1 - rate)` appear correct. `return 'Total: $' + str(total)` does not guarantee two decimal places (e.g., integer 80 would yield “Total: $80”). Teach numeric-to-string formatting rather than treating this as an arithmetic failure.
- **S005:** All three named functions exist, but `return 0` ignores prices, `return total` ignores rate, and `return "Done"` ignores the receipt contract. These may be unfinished placeholders rather than misconceptions; review the assignment with the student and scaffold parameter use, return values and simple examples.
- **S006:** `if not prices: return 0` explicitly addresses the empty case, though `sum(prices)` already does. `if not 0 <= rate <= 1:` and `raise ValueError(...)` demonstrate range validation and exception handling. `round(total * (1 - rate), 2)` yields the required example but can change the expected numeric result (e.g., a total of 1.234 with rate 0 would be rounded to 1.23). Since the specification only requires two decimals in the receipt and does not expressly permit rounding discounts, clarify whether rounding is desired. The receipt itself uses the correct f-string.
- **S007:** `for index in range(len(prices)):` and `total = total + prices[index]` implement accumulation, including the empty case; `discount = total * rate` and `final = total - discount` make the two stages of the discount explicit. `dollars = f"{total:.2f}"` followed by string concatenation meets the receipt format. Direct iteration or `sum` could simplify the indexed loop, but the existing approach is valid by inspection.
- **S008:** The analyzer confirms a syntax error on line 3, “expected ':'”, at `for price in prices`. The source shows an intended accumulator and the other two required function declarations, with `total * (1 - rate)` and a two-decimal f-string. They suggest an intended solution but do not establish working functions. Have the student add the missing colon, rerun static analysis, and then verify behavior under teacher supervision.

## 4. Whole-class patterns
Denominators below are the seven syntax-valid submissions unless otherwise stated. These are manual static classifications, not analyzer-verified runtime outcomes.

- **Totals:** 6/7 (85.7%) appear correct, including empty lists. Three use `sum(prices)` (S001, S003, S006); three use accumulators (S002, S004, S007). S005 ignores the argument.
- **Discount:** 3/7 (42.9%) show an unqualified correct formula (S001, S004, S007); 1/7 (14.3%) has the rounding caveat (S006); 2/7 (28.6%) have incorrect behavior (S003, S005); 1/7 (14.3%) is missing the function (S002).
- **Receipt:** 5/7 (71.4%) appear to meet the exact format (S001, S002, S003, S006, S007). S004 does not enforce decimal precision, and S005 returns unrelated text.
- **Overall core behavior:** 2/7 (28.6%) appear to satisfy every core contract without qualification; S006 is an additional near-match, subject to the rounding clarification. Not a grade or verified pass rate.
- **Strengths:** Six valid submissions have complete function decomposition; five use two-decimal f-string formatting, directly or via an intermediate string. Meaningful names such as `prices`, `total`, `rate`, and `discount` help readability.
- **Weaknesses:** Discount behavior presents the broadest gap (missing, incorrect or qualified for four of seven valid submissions). Formatting issues occur in two; one has a verified parser error. S005's three named functions illustrate the distinction between structure and implementation.
- **Advanced techniques:** S006 uses chained comparison, exception raising, and explicit edge-case handling; S007's intermediate variables support clear arithmetic reasoning. S001's built-in aggregation and concise format are examples of idiomatic code. These are code observations, not student rankings.
- **Closer teacher attention:** S008 needs immediate syntax repair and reassessment; S005 needs an individual check-in on implementing function bodies; S002 needs the missing function; S003 needs percentage reasoning; S004 needs output formatting. Clarify rounding with S006. S001 and S007 can explore optional extensions after core verification.

## 5. Three instructional priorities
1. **Function contracts and systematic checking.** Have students make a three-function checklist, trace parameters and return values, and compare expected results for empty lists, nonempty lists and exact output strings. Support S002, S005 and S008 with targeted check-ins. Model reading a syntax error, fixing the colon and checking again. Keep syntactic validity separate from correctness.
2. **Percentage calculations and boundary cases.** Trace (100, 0.20), rates 0 and 1, and a decimal-valued total. Compare `total * (1 - rate)` with `total - total * rate`. Ask S003 to distinguish rate from monetary amount and S006 to justify the rounding policy. Use short prediction exercises before revising code.
3. **Separate calculation from presentation.** Compare `str(total)` with `f"{total:.2f}"` using 80, 80.5 and 0. Ask students to retain numeric results in calculation functions and return the formatted string from the receipt function. Use S004 and S005 for targeted practice. Offer validation as an extension, not a core requirement.

Suggested teacher review cases (expected outputs derived from the specification; not executed):
- `calculate_total([])` → 0; `calculate_total([2.5, 3, 4.5])` → 10.
- `apply_discount(100, 0.2)` → 80; rates 0 and 1 → 100 and 0 respectively for total 100.
- `apply_discount(1.234, 0)` → 1.234 if no numeric rounding is specified.
- `display_receipt(80)` → "Total: $80.00"; `display_receipt(80.5)` → "Total: $80.50"; `display_receipt(0)` → "Total: $0.00".

## 6. Limitations
No submitted program was executed. Syntax and structure figures come from the supplied verified analysis; source-based behavioral findings require later testing or teacher review. Documentation was not assessed because comments were removed for blind evaluation. Validation is optional, and absence of loops, branches, or validation is not a defect when the specification is otherwise met. The analysis assigns no grades, ranks, or judgments about student ability or effort. Small sample size and synthetic data limit generalization. Privacy flags are analyzer results, not an independent guarantee of privacy.

