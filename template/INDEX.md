# Brain index (template)

Cap: 200 lines or 25 KB, whichever comes first. One line per entry. Open a topic file only when the one-liner is not enough. This file is not evidence.

Schema: `id | status | written (timezone) | last-checked | source pointer | summary`

- `status` is `current`. A row that becomes `superseded` or `expired` is copied verbatim to `archive/INDEX-superseded.md` and removed from this file.
- `last-checked` is the date the pointer was confirmed against the live source.
- The source pointer should be a path, URL, or document name a later agent can open. It is not the proof of the claim.
- When a fact changes, add a new dated row, mark the old row `superseded`, move it verbatim to the archive, and remove it from this file. Do not silently edit a current row.
- Daily status lives as one “Current status” row in its topic file. This index keeps one pointer row per status topic, not a new dated status row each day.
- Only the designated writer edits this file. See `BRAIN-RULES.md`.

## How to use

1. Read this index.
2. Open at most the topic files named in the rows you need.
3. Treat every row as a pointer. Re-check the live source before a merge, a review, or any irreversible step.
4. Do not load the full decision log by default. Start here, then open the log only when a row says you should.

## Entries

Replace the examples below with your own. Keep the file under the cap.

- B-001 | current | 2026-12-01 | last-checked 2026-12-06 | docs/standing-rules.md | Standing rules for the team live in the rules file. Detail: topics/standing-rules.md
- B-002 | current | 2026-12-01 | last-checked 2026-12-06 | docs/decision-log.md | The decision log is a short index plus dated archives. Do not load the archives by default. Detail: topics/decision-log.md
- B-004 | current | 2026-12-22 | last-checked 2026-12-22 | docs/standing-rules.md#approvals | An independent reviewer bot approves the current head of a pull request, and a bot may merge after that approval and green required checks. The human owns irreversible or external actions, tags, releases, and final release. Supersedes B-003 (moved to archive/INDEX-superseded.md).
- B-005 | current | 2026-12-22 | last-checked 2026-12-22 | topics/status.md | Status pointer: the daily status is the single “Current status” row in topics/status.md. Detail lives there, not in a new dated index row.
- B-006 | current | 2026-12-22 | last-checked 2026-12-22 | archive/INDEX-superseded.md | Archive pointer: superseded rows are kept here verbatim. History only; not evidence.
