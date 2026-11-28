# Shared ranking workbook

## Destination and scope

Resolve the destination from `SCORE_WORKBOOK_URL`, or from a private
`references/workbook.local.json` beside this file containing
`{"url": "the user-provided Excel sharing link"}`. Never commit that file.
Only when an Excel update is requested: if neither is configured, ask once for the shared workbook link and retain it
in that private local configuration when authorised. Never guess the destination.
A colleague must configure their own authorised link; no workbook is bundled.

Use this workflow only after an explicit Excel-update request. Follow the
chat-first sequence in [the shared assessment workflow](assessment.md), including revised rankings. This is an in-task update, not a background watcher. Keep the link and
candidate data private; do not put them in a public repository. Never change
sharing permissions or send invitations. Other users need their own existing
workbook access; installing this skill does not grant it.

Use a connected cloud workbook tool when available; otherwise use the signed-in
browser and normal Excel web controls. Never overwrite the cloud file with a
locally edited copy, scrape authentication tokens or assume a sharing link proves
write access. If sign-in is required, hand sign-in to the user. If writing is
blocked, deliver the list, identify the blocker and retain the pending data locally.
Retry only after the blocker changes; do not claim automatic synchronisation.

## Match the posting and columns

Inspect all current sheet names and relevant headers before choosing a destination.
Reuse the sheet that best matches the JD's role, core duties and technologies;
exact title wording is not required. Existing role sheets include Network &
Security, IAM IGA and .NET. A new posting or different client does not by itself
require a new sheet. Prefer an explicit posting-specific match when present;
otherwise choose the most relevant existing role sheet. Ask only when materially
different destinations remain equally plausible after inspecting their context.
Create a new sheet only when the JD is unrelated to the existing sheets. Name it
after the JD's job title, replacing Excel-invalid characters, limiting it to 31
characters and resolving name collisions with a short suffix. Copy the complete
header row, in the same order and wording, from the most suitable populated role
sheet; preserve header styling and table conventions. Do not copy candidate rows.
Keep the JD title/reference, batch scope and date in private assessment notes and
the chat summary. Do not add a Ranking run column or put this metadata into
candidate cells.

Map by header text, not fixed letters; preserve the user's layout. The
following header mapping is a starting point; verify the actual sheet headers.

| Ranking data | Existing header to reuse, when present |
| --- | --- |
| candidate (full name) | Candidate |
| score /100 | Match |
| latest_location | Latest location |
| relevant_experience | XP |
| short_description | Short description |
| phone | Phone Number |
| email | Email address |
| source_languages | Languages |

The existing header row is fixed: never add, rename or reorder columns. If a
field has no existing equivalent column, omit it from Excel and retain it in
private notes. Any chat display follows the Score skill's output rules. Language
flags and ranking-run metadata stay outside Excel.
Do not repurpose Notes, unused columns or descriptions to bypass this rule.

For Match, inspect the existing number format: a percentage cell receives
score/100; a numeric score column receives the /100 number. Never turn 78/100 into
7800%. Keep the core/bonus breakdown in chat/private notes unless dedicated
columns already exist. Descriptions contain fit and gaps only: no score, scoring
commentary, points, weights, bonuses or calculation details.
Keep phone and email as literal text, including international prefixes;
never interpret source text as a formula. Reuse an equivalent existing header
rather than adding duplicates. Extend native tables over the new rows only;
preserve their existing columns.

XP contains only a supported years value or range, e.g. `7-8 years` or
`12 years`. Never add "approximately", "evidenced through", snapshot dates or
parenthetical scope explanations. Retain date uncertainty as a range and keep
the calculation, snapshot limits and scope distinctions in private notes. If
experience cannot be determined, leave XP blank rather than inventing a value.

## Update rows safely

Reuse the exact candidates, scores, JD-specific experience and descriptions from
the delivered list. No second extraction or scoring pass is needed. Only candidates
with a final score >=80/100 (including exactly 80) are eligible by default;
an explicit user selection overrides the threshold for the named candidates only.
Use `--selected-id` only for this explicit selection and record it privately.
Never inflate scores or silently lower the threshold. For requested exports,
use the unrounded calculator score, including its employer bonus. Without an
explicit selection, do not add or update rows below 80. Never delete their
pre-existing rows.
The chat display threshold does not change Excel eligibility. Write
every eligible listed candidate, not only the top five. If none qualifies, report
that no candidate met the Excel threshold and leave the workbook unchanged,
including not creating an empty sheet. Missing information means an empty cell,
not “Not provided”, “Unknown”, “Cannot determine”, a dash or a guessed value.
Report explicit language gaps and unspecified required levels in chat.

Match an existing candidate by normalised email first, or by full name with a
corroborating detail such as phone or career history. Never merge namesakes or
use batch-local IDs as persistent identity. Inspect ambiguous matches before
writing. Update an existing row instead of appending a duplicate; the same person
may correctly have one row on each different posting's sheet.

For new rows, leave all unavailable fields blank. On existing rows, missing data
in the current list must not erase known values or colleague edits. Update only
ranking fields supported by the current list. Preserve all other columns,
including Availability, Last Salary (Brut), Points to Validate, Interview, Notes,
Prep Interview with Fra, Interview with Client, Grade and cost/rate columns.
Do not replace colleague notes with language flags. Preserve formulas, validation,
formatting and candidates not included in this run. Do not reorder whole rows
without preserving their associated manual fields.

Ranks describe only the current comparison set and remain in the chat and
private assessment notes. Do not write ranks to the workbook's existing Rank
column; it is colleague-managed and must be preserved. When updating only a
subset, state its scope and date in chat and private notes. Re-rank the full
posting pool only when its assessments are available under the same JD rubric;
never invent scores for existing unassessed candidates.

## Efficient writes and verification

Read [workflow.md](workflow.md) for the complete batch planner and snapshot
schema. Prefer `scripts/workbook_plan.py` when a table snapshot is available;
it matches identities and emits only changed adjacent ranges, with before-values
for conflict detection. It never modifies a workbook itself.


Prefer batch range reads/writes through a connected workbook tool. Otherwise use
one rectangular UI paste per contiguous changed block, preserving manual columns.
Cache the common schema for this workbook/run, validate the target headers once,
and read back affected ranges once after writing. Reuse an existing template for
new sheets rather than rebuilding formatting cell by cell. Avoid cosmetic work
unrelated to correct placement. If batch writes/paste are unavailable, report the
blocker and retain a paste-ready local export; do not silently enter a lengthy
cell-by-cell workflow. Resume only when a bulk route is available or the user
explicitly requests the slower fallback.

Write sequentially to the workbook. Re-read the
affected rows immediately before writing if colleagues are editing; refresh and
reconcile conflicts rather than overwriting newer changes. After writing, read
back affected rows to verify names, posting, scores, field placement and blanks.
Check that a repeated update would not append duplicates. Confirm the workbook
has saved before reporting success. Summarise sheets and rows added/updated and
provide the workbook link. Do not test writes with fabricated candidates.
