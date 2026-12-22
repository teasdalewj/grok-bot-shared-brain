# A shared brain and reviewer gates for multi-agent teams

I have been building a multi-agent engineering team on Grok Bot: 25 specialist agents, coordinated by a Chief of Staff bot, with me as the sole approver of anything irreversible.

The aim is simple. Reduce handoffs, and make the cost much lower, without giving up human accountability.

This repository is a public write-up of that pattern, plus a copy-ready template. It is not a product, and it does not contain the private research repository where the work runs. I am also doing PhD research on trustworthy AI for safety-critical requirements; the pattern here is the operating system I use to keep a large agent team cheap enough to run every day and accountable enough to trust.

## Why this exists

A team of agents is only useful if two things stay true:

1. Handoffs are short and checkable. The next agent should not have to reread a growing history to know what is in scope, what is done, and what still needs a human.
2. The cost of getting oriented stays low. If every bot loads a long decision log at the start of a turn, the team gets more expensive as the work accumulates.

The design that follows is how I keep both true: a small shared index that points at detail, independent review gates, and a human as the only person who can approve an irreversible step.

## Team structure

The team is organized into domain groups. Each group has an independent reviewer who does not approve its own work. A delivery-manager bot keeps a live board. A small ops bot, CoS Ops, runs bookkeeping routines. I sit at the top and keep approval authority for irreversible or external actions, tags, releases, and final release. Since December 22, 2026, pull requests no longer need my approval: an independent reviewer bot approves the current head, and a bot may merge after that approval and green required checks.

![Team hierarchy: the human at the top owns irreversible actions and final release, an independent reviewer bot approves pull requests and a bot may merge, CoS Ops is a bookkeeping helper, and a shared brain, board, and decision log sit at the bottom](images/brain-system-05-hierarchy.png)

A few rules make the picture work:

- Human accountability for irreversible steps. Agents can prepare, review, approve a pull request, and merge it. They cannot send, post, purchase, delete, share, submit, or make a final release on their own. I can still hold a pull request or request changes.
- Independent review gates. The agent that authors a change is never the agent that approves it.
- Shared memory at the bottom, not a chain of private recaps. The Chief of Staff is the only writer of the shared brain and of the standing decision log. The delivery manager is the only writer of the live board.
- An approval covers exactly the item that was shown. If the work changes, it needs a fresh approval.

The roster I measured on December 6, 2026, is 25 specialist Grok Bot agents plus the Chief of Staff coordinator. Some specialists may be paused; the count is the full roster, not only the bots running that day.

## The shared-brain pattern

Memory was the cost problem. A standing decision log is useful, but loading all of it every turn does not scale. On December 6, 2026, in America/Chicago, that log (the short index plus the monthly archives then on file) was 75,262 tokens, measured with tiktoken and the `cl100k_base` encoding. The shared brain replaces that default load with a small `INDEX.md`: 4,742 tokens, 56 lines, 14,183 bytes, under a cap of 200 lines or 25 KB, whichever comes first. Topic files sit behind the index and are opened only when a row says they are needed.

That is 93.7% less context to load, shown as 94%. It is a comparison of what a bot reads to get its bearings, not a claim about total usage cost.

![Context-load comparison: on December 6 the shared index was 4,742 tokens against a 75,262-token decision log, 94% less to load each turn; on December 22 the index went from 8,767 tokens before cleanup to 2,135 tokens after](images/brain-system-04-savings.png)

The operating rules are as important as the file layout:

- **One writer.** Only the Chief of Staff writes the index and topic files. Other agents may propose an entry. They do not edit the brain themselves. Research on agent-written memory is one reason for this, discussed below.
- **Notes are pointers, not evidence.** An index row is a short summary plus a pointer to the live source. The brain is never the proof of a claim.
- **Re-check the live source** before a merge, a review, or any irreversible step.
- **A regular cleanup pass** keeps the index small: confirm short-lived rows against the live source, mark stale rows superseded instead of silently editing them, drop anything a repository or a status check already answers, and stay under the cap.
- **Superseded rows leave the index** (since December 22, 2026). When a row is superseded, it is copied verbatim to `archive/INDEX-superseded.md` and removed from `INDEX.md`, so the index holds only current rows.
- **Daily status lives in topic files** (since December 22, 2026). Each status topic keeps one “Current status” row in its own topic file, rewritten in place, and `INDEX.md` keeps one pointer row to that topic instead of a new dated status row each day.

![Brain layout after the December 22 cleanup: INDEX.md pointer rows lead to topic status files, superseded rows move to an archive, and CoS Ops runs bookkeeping routines](images/brain-system-06-layout.png)

The `template/` directory in this repository has a ready-to-copy index, a topic-note template, the brain rules, and a small script that repeats the token comparison.

## The change pipeline

Work moves through an evidence-governed pipeline, described here in generic terms:

1. An author agent opens a change and writes a handoff brief with verifiable done-checks.
2. An independent reviewer bot checks the change against the brief and approves the current head when it passes.
3. A method or fit check confirms the change is the work that was asked for, not a substitute.
4. A CI guard has to pass on the exact head that will be merged.
5. A bot merges once the reviewer bot’s approval is on the current head and the required checks are green. Since December 22, 2026, my approval is not required for this step. Tags, releases, and the final release stay with me, and I can still hold a pull request or request changes.

Rework is capped at two rounds. After that, the issue is escalated to the human, not sent around the loop again. If the head changes after an approval, the approval does not carry forward.

A private working log records 89 reviewed pull requests landed through December 6, 2026, under the earlier rule that I merged each one myself. That is a count from the log, not a live census of a public GitHub repository.

One caveat: a repository setting such as “require review from Code Owners” can still make the hosting platform ask for a human code-owner review on protected workflow files, even when the team rule no longer requires it.

`template/REVIEW-GATES.md` and `template/HANDOFF-BRIEF.md` are the copy-ready versions of these rules and of the brief I want at each handoff.

## What changed on December 22, 2026

- **Superseded rows moved to an archive.** Superseded index rows were copied verbatim to `archive/INDEX-superseded.md` and removed from `INDEX.md`. The live index went from 85 lines and 25,567 bytes (33 bytes under the 25 KB cap) to 35 lines. After a later update the same day it is 35 lines, 6,978 bytes, and 2,135 tokens (tiktoken `cl100k_base`).
- **Status moved into topic files.** A daily status no longer adds a new dated row to `INDEX.md`. Each status lives as one “Current status” row in its topic file, and the index keeps one pointer row to that topic.
- **A bookkeeping helper bot.** The usage watch and the nightly mirror moved to a small ops bot, CoS Ops, so they do not re-read the long coordinator chat. Routines that message me stay with the Chief of Staff. The brain cleanup also stays with the Chief of Staff, because it writes the brain.
- **A cheaper usage watch.** It now checks a small state file first and stops if nothing meaningful changed.
- **A weekly routine check.** The Monday review now lists each routine with its runs, useful runs, and a keep, fix, or delete candidate. It does not delete routines by itself.
- **Review findings into CI checks.** Repeated review findings are being turned into CI regression checks. These are drafts in progress, not merged checks.
- **Bots approve and merge pull requests.** On December 22, 2026, I changed the rule so bots can approve and merge pull requests on their own, and my approval is not needed for that step. An independent reviewer bot approves the current head, and a bot may merge after that approval and green required checks. I still own irreversible or external actions, tags, releases, and final release, and I can still hold a pull request or request changes.

## What the measurements are, and what they are not

| Figure | What it is | What it is not |
|---|---|---|
| 4,742 vs 75,262 tokens (94% less to load) | File sizes in tiktoken `cl100k_base`, measured December 6, 2026, America/Chicago. The index versus the decision-log index plus the October and November archives then on file. | A report of total usage, dollar cost, or latency across a week of work. |
| 25 specialist bots + a Chief of Staff | The roster on that date, including paused specialists. | "About 30," and not a claim that all 25 are active every day. |
| Index 25,567 → 6,978 bytes (December 22, 2026) | `INDEX.md` file size before the December 22 cleanup (85 lines, 8,767 tokens) and after it, measured after the 12:50 PM CT update (35 lines, 2,135 tokens). | A new savings percentage against the decision log. The 94% figure above is the December 6 comparison. |
| 89 reviewed pull requests through December 6, 2026 | Landed, independently reviewed changes recorded in a private working log. | An exact public GitHub total, and not a list of issue numbers. |

An earlier snapshot on November 29, 2026, showed 3,181 vs 49,244 tokens, also about 94% less to load. The index grows as work continues; the cap and the cleanup pass are what keep the load from following the log.

## Research basis

I did not start from a vendor memory product. The pattern is a small markdown index, topic files behind it, one writer, and a cleanup pass. These public sources describe related ideas.

- [The components of agent memory](https://www.anthropic.com/research/components-of-agent-memory) (Anthropic, November 6, 2026). Describes a small index plus topic files, and a "dreaming" pass that regularly fixes or removes stale notes. Our cleanup pass is the part we adopted. Claude Code's auto memory documents the same 200-line / 25 KB index cap in [How Claude remembers your project](https://code.claude.com/docs/en/memory).
- [FEB-30](https://arxiv.org/abs/2610.22209) (*Beyond Downstream QA: Rethinking How We Evaluate Agent Memory*). In that study, a representative memory system classified write operations (create, update, reinforce, supersede) correctly only about 20% of the time, a failure that downstream question-answering scores did not show. That is a reason for one writer, and for treating notes as pointers rather than letting agents maintain the store themselves.
- [What Moves a LoCoMo Score?](https://arxiv.org/abs/2611.19199) (November 2026). Changing only the answer prompt moved a LoCoMo score by up to 9.3 points; changing only the judge moved a score by up to 7.2 points. Vendor or benchmark scores, by themselves, are a weak reason to switch memory products.
- [HEAMS](https://arxiv.org/abs/2611.20144) (*Holistic Evaluation of Agent Memory Systems*, November 2026). Performance and efficiency scores can sit beside weak privacy, security, or user-sovereignty results. That is another reason not to choose a memory system on a single leaderboard number.
- [Letta MemFS](https://docs.letta.com/concepts/memfs). Uses the same broad shape: a small index in context, with directories and topic files read when needed.

I looked at switching to a dedicated memory product and at letting agents write wiki-style notes themselves. I skipped both. The research above gave no reason to change a small index that one writer maintains.

## Limitations and honest caveats

- **Load is not the same as bill.** The 94% figure is the reduction in tokens loaded to get bearings. A coding slice, a review, or a long tool session will still spend tokens on the work itself.
- **The index is a pointer layer, not a source of truth.** If a bot treats a row as evidence and skips the live check, the design has already failed.
- **The single-writer rule is discipline, not a lock.** On a shared machine, more than one agent can technically edit the same files. The rule has to be written down, reviewed, and enforced in process.
- **The pull-request count is from a private log.** It supports the claim that the pipeline is in daily use. It is not a public repository you can click through.
- **This is one operator's pattern.** It assumes an independent reviewer that will not approve a head that has changed, and a human who still steps in for irreversible actions, holds, and final release. It also assumes you will cap rework and escalate instead of looping.
- **I have not published a controlled A/B of this pattern against a vendor memory store on the same workload.** The token comparison is a file-size measurement, repeated with a script you can run on your own files.

## How to adopt it

1. Copy the `template/` directory into your own workspace.
2. Name one writer. No other agent should edit `INDEX.md` or `topics/`.
3. Set the cap (200 lines or 25 KB is a reasonable default) and put the index format in your agent instructions: read the index first, open at most the topic files the rows name, and re-check the live source before anything irreversible.
4. Point `template/measure_tokens.py` at your index and at the log you used to use as default context:

   ```bash
   pip install -r template/requirements.txt
   python template/measure_tokens.py path/to/INDEX.md path/to/decision-log.md
   ```

   You can pass more than one log file. The script adds their token counts together.
5. Adopt the review gates in `template/REVIEW-GATES.md`. The important pieces are independence, a two-round rework cap, and "an approval covers exactly the item shown."
6. Require a `HANDOFF-BRIEF.md` with verifiable done-checks at each handoff, so the next agent (and the human) can see what "done" means without a verbal recap.
7. Run a cleanup pass on a schedule. The checklist is in `template/BRAIN-RULES.md`.

If you adopt this and find a better cap, a better entry format, or a failure mode I have not listed, I want to hear about it. The point of publishing the template is so other builders can copy the parts that work and improve the rest.

## License

MIT. See [LICENSE](LICENSE).
