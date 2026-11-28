---
name: score
description: Produce concise CV-to-JD candidate rankings with fit/gap summaries. For evidence tables and match metrics use the separate Score Detailed skill. Update Excel only when requested.
---

# Score

Follow [the shared assessment workflow](references/assessment.md). Reuse its
rubric, evidence cache and `scripts/rank.py`; this skill has no detailed mode.
For detailed tables, use the separate `score-detailed` skill.

## Chat output

Assess every candidate privately. Display only unrounded scores >=60/100 unless
the user explicitly requests lower-scoring profiles. Use calculator order/ranks;
if none qualifies, say so without listing names. Show only rank, match percentage,
full name, supported city/country and a concise fit/gap description. Show phone
and email only for unrounded scores >=80/100. Do not show years, languages,
language flags, breakdowns or weighting explanations. Keep score percentages in
their labelled field, not descriptions. Default to English and rank each JD
separately. Do not invent a strong shortlist when evidence is insufficient.

Deliver chat first. Inspect or update Excel only when explicitly requested, using
[the shared workbook workflow](references/shared-workbook.md).
