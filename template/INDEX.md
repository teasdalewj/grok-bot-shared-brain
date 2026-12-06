# Brain index (template)

Cap: 200 lines or 25 KB, whichever comes first. One line per entry. Open a topic file only when the one-liner is not enough. This file is not evidence.

Schema: `id | status | written (timezone) | last-checked | source pointer | summary`

- `status` is `current` or `superseded` (optional third value: `expired`).
- `last-checked` is the date the pointer was confirmed against the live source.
- The source pointer should be a path, URL, or document name a later agent can open. It is not the proof of the claim.
- When a fact changes, add a new dated row and mark the old row `superseded`. Do not silently edit a current row.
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
- B-003 | superseded | 2026-12-02 | last-checked 2026-12-05 | topics/release-policy.md | (superseded by B-004) Earlier note on who approves a final release.
- B-004 | current | 2026-12-05 | last-checked 2026-12-06 | docs/standing-rules.md#approvals | The human approver approves only the final release and each pull request. Tags and releases stay human-only.
