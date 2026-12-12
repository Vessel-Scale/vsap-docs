---
tags:
  - assessments
---

# Read Assessment Scores

Scores come from the assessment’s configured answer values, category structure, scoring method, and score ranges. The visualization displays those results; a chart style does not by itself choose the scoring method.

## Interpret a result

Check the selected assessment and category, included responses, and the configured minimum and maximum before comparing values. Averaged and summed methods answer different questions. Normalized percentages help compare position within a configured score range; see the [Library scoring reference](../library/scoring.md) for formulas and examples.

Current score views can use threshold-based bars and performance bands. Labels such as At Risk, Could Improve, and Optimal are examples; the template’s configured ranges and terminology determine the actual interpretation.

Missing scores remain missing data rather than zero. Deleted questions or categories should not contribute to the active result. After changing response inclusion or reviewing new responses, recheck the displayed totals and category context.

Finalized dashboard and peer comparisons exclude in-progress assessments. Use the underlying responses and evidence to explain what a score means before proposing actions.

[Scoring configuration](../library/scoring.md) · [Assessment analysis](details.md#analysis-responses-and-evidence) · [Report Builder](report-builder.md) · [Dashboard](../dashboard/index.md)

## Assessor scoring

![Four assessor scoring modes](../assets/screenshots/v279/assessor-scoring-modes.jpg)

Configure **Assessor Scoring → Report scores** on the assigned assessment, then review and enter scores in **Report Builder**.

| Mode | Effect on reports |
| --- | --- |
| Response scores only | Reports use respondent scores. Previously entered assessor scores are retained. |
| Assessor and response scores (with delta) | Shows assessor and respondent results together, with their difference when both are available. |
| Assessor scores only | Uses the assessor score policy for report results. Review missing scores before sharing. |
| Assessor category score override | Changes category totals while preserving original question scores and responses. |

For question-level scoring, enter scores within each question’s configured range. Category controls let you select the respondent result, calculated assessor result or a custom category score where offered. In category override mode, select the category result directly without replacing question answers. Missing values are not a zero score or a meaningful delta. In assessor-only mode, review every required assessor score; a missing selected category score can also leave the overall report score unavailable.

Save changes in Report Builder and review the final report. You can change the mode after closure; turning it off preserves entered assessor scores. Regenerate a PDF when saved scores change: an existing PDF is a snapshot.

## Industry averages

![Industry comparison period choices](../assets/screenshots/v279/industry-average-period.jpg)

The **Industry average period** setting chooses the comparison window used in reports, or **Do not include industry average in reports**. The available periods are **Include responses from all years** and **Same year as the assessment**. An assigned assessment can use its assessment type’s default or an explicit override. This is independent of the client portal’s **Show industry average by question** switch.

Industry results may be unavailable when there is insufficient eligible comparison data. An unavailable average is not zero and does not indicate a poor score. Compare like-for-like questions and scoring methods, and discuss the context with the client.
