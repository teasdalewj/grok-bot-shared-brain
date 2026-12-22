# Brain rules

A shared brain is a small markdown index plus topic files. It exists so every agent can get its bearings without loading a growing log.

## Single writer

- Name one writer (in this pattern, a Chief of Staff agent).
- Other agents may read the index and topic files, and may propose an entry to the writer.
- Other agents must not create, edit, or delete files in the brain.
- If agents share a machine account, this rule cannot be enforced with file permissions. It is a process rule. Record it in the team instructions, and treat an unexpected write as an incident: restore from the last known good copy and tell the human operator.

## Notes are pointers

- The brain is never evidence. An index row is a short summary and a pointer to a live source.
- Do not store secrets, passwords, tokens, or key values in the index or in topic files.
- Do not copy information that git, the code, or a live status check can answer.
- When a fact changes, mark the old row `superseded`, copy it verbatim to `archive/INDEX-superseded.md`, remove it from `INDEX.md`, and add a new dated row. Do not silently rewrite history, and do not keep `superseded` or `expired` rows in the index.
- Fast-changing daily status does not get a new dated row in `INDEX.md`. Keep one “Current status” row in the topic file for that status, and keep one pointer row in `INDEX.md` to that topic.

## Re-check the live source

Before a merge, a review, or any irreversible or external step (send, post, trade, purchase, delete, share, submit, final release):

1. Read the relevant index row.
2. Open the source it points to.
3. Confirm the fact is still current.
4. Only then act.

If the source cannot be opened, do not treat the index row as sufficient.

## Cleanup pass checklist

Run this after a batch of finished work, and on a regular schedule (daily is a reasonable default).

- [ ] Only the designated writer runs the pass.
- [ ] Back up the index before writing (for example, a dated `INDEX.bak-...` copy).
- [ ] Live-check every short-lived status row against its source.
- [ ] On drift, mark the old row `superseded`, append it verbatim to `archive/INDEX-superseded.md`, remove it from `INDEX.md`, and add a new dated row. Do not silently edit.
- [ ] Confirm no row with status `superseded` or `expired` remains in `INDEX.md`.
- [ ] For each daily status, update the single “Current status” row in its topic file in place. Update the dates on its pointer row in `INDEX.md`; do not add a new dated status row to the index.
- [ ] Drop task state and anything a repository or a status check already answers.
- [ ] Keep `INDEX.md` at or under 200 lines or 25 KB, whichever comes first.
- [ ] Confirm each remaining pointer still leads to the right live source.
- [ ] If nothing changed, stop. If something changed, record a one-line note in the decision log.

Optional but useful:

- [ ] Provide an inbox where other agents can append proposed entries. Only the writer promotes or rejects them.
- [ ] Set review or expiry windows by type (for example, short-lived status rows expire in a day; standing rulings are superseded, never silently dropped).
